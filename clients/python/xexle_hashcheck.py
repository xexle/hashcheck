"""Read-only Xexle HashCheck client for Python 3.10+."""

import argparse
import hashlib
import http.client
import json
import os
import re
import stat
import sys
import time
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlencode

SOURCES = ("not_found", "service_listed", "validator_submitted", "user_reported")


@dataclass(frozen=True)
class Result:
    code: int

    @property
    def source(self) -> str:
        return SOURCES[self.code]


class LookupFailure(Exception):
    """The lookup did not produce a complete, valid result."""


def hash_file(path: str | Path) -> str:
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise ValueError(f"Expected a regular file: {path}")
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _files(root: Path) -> Iterator[Path]:
    for entry in root.iterdir():
        mode = entry.lstat().st_mode
        if stat.S_ISDIR(mode):
            yield from _files(entry)
        elif stat.S_ISREG(mode):
            yield entry


class HashCheck:
    def __init__(self, *, test_port: int | None = None):
        if test_port is not None and not 1 <= test_port <= 65535:
            raise ValueError("Invalid test port")
        self._test_port = test_port

    def _lookup(self, batch: list[str]) -> dict[str, Result]:
        conn = (http.client.HTTPConnection("127.0.0.1", self._test_port, timeout=30)
                if self._test_port else
                http.client.HTTPSConnection("hashcheck.xexle.com", timeout=30))
        body = urlencode({"hashes": ",".join(batch), "include_missing": 1})
        try:
            conn.request("POST", "/api/check", body, {
                "Content-Type": "application/x-www-form-urlencoded",
            })
            response = conn.getresponse()
            if not 200 <= response.status < 300:
                raise LookupFailure(f"HashCheck HTTP {response.status}")
            raw = response.read(1048577)
            if len(raw) > 1048576:
                raise LookupFailure("Oversized response")
            reply = json.loads(raw)
        finally:
            conn.close()

        if not isinstance(reply, dict) or reply.get("status") is not True:
            raise LookupFailure("Lookup failed")
        if reply.get("message", "") != "":
            raise LookupFailure(str(reply["message"]))
        data = reply.get("data")
        if not isinstance(data, dict) or set(data) != set(batch):
            raise LookupFailure("Incomplete lookup")
        if any(type(code) is not int or code not in range(4) for code in data.values()):
            raise LookupFailure("Invalid lookup code")
        return {key: Result(code) for key, code in data.items()}

    def check_hashes(self, hashes: Iterable[str]) -> dict[str, Result]:
        unique = {}
        for value in hashes:
            if not isinstance(value, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", value):
                raise ValueError("Expected a hexadecimal SHA-256 digest")
            unique[value.lower()] = None
        if not unique:
            raise ValueError("Supply at least one SHA-256 digest")
        keys = list(unique)
        results = {}
        for offset in range(0, len(keys), 100):
            if offset:
                time.sleep(10)
            results.update(self._lookup(keys[offset:offset + 100]))
        return results

    def check_file(self, path: str | Path) -> Result:
        digest = hash_file(path)
        return self.check_hashes([digest])[digest]

    def check_directory(self, directory: str | Path) -> dict[str, Result]:
        if not stat.S_ISDIR(os.lstat(directory).st_mode):
            raise ValueError("Expected a directory")
        files = {str(p): hash_file(p) for p in _files(Path(directory))}
        if not files:
            return {}
        codes = self.check_hashes(files.values())
        return {name: codes[digest] for name, digest in files.items()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["hash", "file", "dir"])
    parser.add_argument("values", nargs="+")
    args = parser.parse_args()
    if args.mode != "hash" and len(args.values) != 1:
        parser.error("Supply exactly one path")
    try:
        port = os.environ.get("HASHCHECK_TEST_PORT")
        client = HashCheck(test_port=int(port) if port is not None else None)
        if args.mode == "hash":
            results = client.check_hashes(args.values)
        elif args.mode == "file":
            results = {args.values[0]: client.check_file(args.values[0])}
        else:
            results = client.check_directory(args.values[0])
        print(json.dumps({key: r.code for key, r in results.items()}))
    except (OSError, ValueError, http.client.HTTPException, LookupFailure) as exc:
        print(f"HashCheck: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
