# Bash

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

需要 Bash 3.2 或更高版本、OpenSSL、curl、jq 1.6 或更高版本以及标准 Unix 工具。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

用 `source` 加载脚本即可复用其中的函数。退出状态码非零表示查询失败。

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

`hashcheck_sha256 PATH` 在本地计算哈希值，`hashcheck_hashes HASH [HASH ...]` 查询一组哈希值，`hashcheck_dir PATH` 递归检查目录。客户端将路径、哈希值和结果保存在私有临时目录中，并在退出时将其删除。
