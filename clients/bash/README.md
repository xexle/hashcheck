# Bash

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Requires Bash 3.2+, OpenSSL, curl, jq 1.6+, and standard Unix utilities. Run one command from this directory.

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

Source the script to reuse its functions. Results are JSON objects keyed by file path or lowercase hash. The directory command includes the directory in each path.

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

Use `hashcheck_sha256 PATH` to compute a digest locally, `hashcheck_hashes HASH [HASH ...]` to look up digests, and `hashcheck_dir PATH` for recursive checks. The client uses a private temporary directory for paths, hashes and results, then removes it on exit.

Each operation pauses ten seconds between batches. Space separate operations at least ten seconds apart on the same IP. Treat nonzero exit codes as failed checks.
