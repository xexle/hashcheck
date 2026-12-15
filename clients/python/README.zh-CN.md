# Python

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用 Python 3.10 或更高版本。无需额外安装依赖包。

## 在当前目录运行

```sh
python3 xexle_hashcheck.py file README.md
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

在当前目录运行示例，或将 [xexle_hashcheck.py](xexle_hashcheck.py) 复制到应用中。

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)` 离线计算 SHA-256，返回小写十六进制字符串。`client.check_hashes([digest, ...])` 将小写哈希值映射到结果。`client.check_directory(path)` 将文件路径映射到结果，即使内容相同，也会保留各自的路径。每个结果都有 `code` 和 `source` 字段。

查询失败表示**无法得出结论**。在应用调用客户端的地方捕获 `LookupFailure`、`OSError`、`http.client.HTTPException` 和 `ValueError`。请参阅[审核队列示例](../../examples/README.zh-CN.md)及其[源代码](../../examples/review.py)。
