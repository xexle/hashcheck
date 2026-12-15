"""Exercise a built client against a loopback-only fixture. No files leave this machine."""

import hashlib
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
from urllib.parse import parse_qs


def digest(data):
    return hashlib.sha256(data).hexdigest()


def code(key):
    return int(key[-1], 16) % 4


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        assert self.path == "/api/check"
        assert self.headers.get_content_type() == "application/x-www-form-urlencoded"
        body = self.rfile.read(int(self.headers["Content-Length"])).decode("ascii")
        fields = parse_qs(body, strict_parsing=True, keep_blank_values=True)
        assert set(fields) == {"include_missing", "hashes"} and fields["include_missing"] == ["1"]
        assert len(fields["hashes"]) == 1
        keys = fields["hashes"][0].split(",")
        self.server.calls.append((time.monotonic(), keys))
        data = {h: code(h) for h in keys}
        reply = {"status": True, "data": data}
        case = self.server.case
        status = 200
        if case == "limit":
            reply["message"] = "Please wait 7 seconds before the next request."
        elif case == "blocked":
            reply.update(data={}, message="This IP is not allowed to use HashCheck.")
        elif case == "failed":
            reply["status"] = False
        elif case == "missing":
            del data[keys[0]]
        elif case in ("unknown", "string", "boolean", "fraction", "null"):
            data[keys[0]] = dict(unknown=4, string="0", boolean=False, fraction=1.5, null=None)[case]
        elif case in ("redirect", "unavailable"):
            status = 307 if case == "redirect" else 503
        payload = b"{" if case == "corrupt" else json.dumps(reply).encode()
        self.send_response(status)
        if status == 307:
            self.send_header("Location", "/api/check")
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def check(command, server, root):
    def run(*args, case="ok"):
        server.case = case
        server.calls = []
        env = dict(os.environ, HASHCHECK_TEST_PORT=str(server.server_port),
                   NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
        process = subprocess.run([*command, *args], timeout=35, capture_output=True, env=env)
        detail = (case, process.returncode, process.stdout[:240], process.stderr[:240])
        if case != "ok":
            assert process.returncode != 0 and not process.stdout.strip() and process.stderr, detail
            assert len(server.calls) == (0 if case == "local" else 1), detail
            return
        assert process.returncode == 0, detail
        output = json.loads(process.stdout)
        assert isinstance(output, dict) and all(type(c) is int for c in output.values()), detail
        return output

    hashes = [f"{i:064x}" for i in range(10, 111)]
    first = hashes[:4]
    assert run("hash", first[0].upper(), *first) == {h: code(h) for h in first}
    assert len(server.calls) == 1 and sorted(server.calls[0][1]) == first
    run("hash", first[0], "a" * 63, case="local")
    run("hash", "g" * 64, case="local")
    run("hash", case="local")
    assert run("dir", root) == {} and not server.calls
    nested = root / "sub dir"
    nested.mkdir()
    path = nested / "тест 1.bin"
    data = b"local bytes\x00" * 90000
    path.write_bytes(data)
    duplicate = root / "duplicate"
    duplicate.write_bytes(data)
    empty = root / "empty"
    empty.touch()
    link = root / "link"
    link.symlink_to(path)
    (nested / "loop").symlink_to(root, target_is_directory=True)
    run("file", link, case="local")
    assert run("file", path) == {str(path): code(digest(data))}
    assert len(server.calls) == 1 and server.calls[0][1] == [digest(data)]
    assert run("dir", root) == {str(p): code(digest(p.read_bytes())) for p in (path, duplicate, empty)}
    assert len(server.calls) == 1 and sorted(server.calls[0][1]) == sorted([digest(data), digest(b"")])
    for case in ("limit", "blocked", "failed", "missing", "unknown", "string",
                 "boolean", "fraction", "null", "corrupt", "redirect", "unavailable"):
        run("hash", *first, case=case)
    assert run("hash", *hashes) == {h: code(h) for h in hashes}
    assert [len(batch) for _, batch in server.calls] == [100, 1]
    delay = server.calls[1][0] - server.calls[0][0]
    assert delay >= 10, delay
    print(f"PASS {Path.cwd().name} (101 hashes, 100 + 1, {delay:.3f} s apart)")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) < 2:
        sys.exit("Usage: python3 tests/contract.py COMMAND [ARG ...] without -O")
    with tempfile.TemporaryDirectory() as temp, HTTPServer(("127.0.0.1", 0), Handler) as local:
        threading.Thread(target=local.serve_forever, daemon=True).start()
        try:
            check(sys.argv[1:], local, Path(temp))
        finally:
            local.shutdown()
