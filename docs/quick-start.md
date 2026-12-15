# Quick start

**English** · [简体中文](zh-CN/quick-start.md) · [Español](es/quick-start.md) · [Português](pt-BR/quick-start.md) · [Deutsch](de/quick-start.md) · [Français](fr/quick-start.md) · [Русский](ru/quick-start.md) · [한국어](ko/quick-start.md)

[Home](../README.md)

## Check one file

Open the project folder. Choose **one** command. Each example below checks the same local README and makes a real request to HashCheck. Use [the local tests](../CONTRIBUTING.md) to try the clients without sending hashes to the service.

| Language | Run from the repository root |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

The shell commands target macOS and Linux. Java and Rust may download dependencies on the first build. TypeScript uses the adjacent JavaScript module. See [requirements](../README.md).

## Change the input

Replace the final `file README.md` with one of the following.

- `hash DIGEST [DIGEST ...]` checks 64-character hexadecimal SHA-256 values. Output keys are lowercase digests.
- `file "my file.bin"` checks one regular file. Output keys are local paths.
- `dir ./uploads` checks regular files recursively, skipping symbolic links. An empty directory returns `{}` without making a request.

On success the command writes a JSON object of [codes](response-codes.md). On failure it writes a diagnostic to stderr and exits with a nonzero status. Check that status before reading output. Keep the [shared IP limit](limits.md) in mind even across different programs.

For HTTP only, see [the curl example](api.md). To use a library, see the [examples](../examples/README.md).
