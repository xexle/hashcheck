# Go

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use Go 1.22 or newer. All dependencies are in the standard library. Run one command from this directory.

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

For local development, import `xexle/hashcheck` from this module. In another project, copy `hashcheck.go` into a package and adjust the import path.

```go
package main

import (
    "fmt"
    "log"
    "xexle/hashcheck"
)

func main() {
    client := hashcheck.Client{}
    code, err := client.CheckFile("example.bin")
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(code, code.Source())
}
```

`client.CheckHashes([]string{...})` returns codes keyed by lowercase digest. `client.CheckDirectory(path)` returns codes keyed by file path, including the directory. `hashcheck.HashFile(path)` only computes the local digest.

Each operation pauses ten seconds between batches. Space separate operations at least ten seconds apart on the same IP. Always check errors before reading results.
