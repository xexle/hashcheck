"""Run from the repository root with python3 examples/review.py DIRECTORY."""
import argparse
import http.client
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "clients" / "python"))
from xexle_hashcheck import HashCheck, LookupFailure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    args = parser.parse_args()
    try:
        results = HashCheck().check_directory(args.directory)
    except (LookupFailure, OSError, http.client.HTTPException, ValueError) as exc:
        print(f"Review incomplete: {exc}", file=sys.stderr)
        return 1
    for path, result in results.items():
        if result.code:
            print(json.dumps({"path": path, "review_source": result.source}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
