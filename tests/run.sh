#!/usr/bin/env bash
# Run from the repository root. All lookup requests go to the local fixture.
set -eu
cd "$(dirname "$0")/.."
if [ "$#" -eq 0 ]; then
    set -- python javascript typescript php bash go java rust csharp
fi
for client in "$@"; do
    (
        cd "clients/$client"
        test_client() { python3 ../../tests/contract.py "$@"; }
        case "$client" in
            python) test_client python3 xexle_hashcheck.py ;;
            javascript) test_client node cli.mjs ;;
            typescript) test_client node cli.mts ;;
            php) test_client php cli.php ;;
            bash) test_client bash hashcheck.sh ;;
            go)
                go vet ./...
                tmpdir=$(mktemp -d)
                trap 'rm -f "$tmpdir/hashcheck"; rmdir "$tmpdir"' EXIT
                go build -o "$tmpdir/hashcheck" ./cmd/hashcheck
                test_client "$tmpdir/hashcheck"
                ;;
            java)
                sh build.sh
                test_client java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck
                ;;
            rust)
                cargo build --locked --bin hashcheck
                test_client "${CARGO_TARGET_DIR:-target}/debug/hashcheck"
                ;;
            csharp)
                dotnet build -c Release --disable-build-servers
                test_client dotnet bin/Release/net10.0/HashCheck.dll
                ;;
            *) echo "Unknown client: $client" >&2; exit 2 ;;
        esac
    )
done
