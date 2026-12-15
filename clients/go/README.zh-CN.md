# Go

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用 Go 1.22 或更高版本。客户端仅依赖标准库。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

在本模块中开发时可直接导入 `xexle/hashcheck`。在其他项目中，请将 [hashcheck.go](hashcheck.go) 复制到一个包中并调整导入路径。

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

`client.CheckHashes([]string{...})` 返回以小写哈希值为键的结果代码。`client.CheckDirectory(path)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`hashcheck.HashFile(path)` 仅在本地计算 SHA-256，不发送请求。

读取结果之前务必检查 `err`。
