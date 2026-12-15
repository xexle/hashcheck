# 集成示例

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[首页](../README.zh-CN.md)

## 审核传入的文件

在仓库根目录运行以下命令，将 `./uploads` 替换为您有权检查的本地目录。

```sh
python3 examples/review.py ./uploads
```

[review.py](review.py) 使用 [Python 客户端](../clients/python/README.zh-CN.md)，为每个匹配项输出一行 JSON。以下示例中的文件名和结果均为虚构。

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

脚本不会修改文件。审核人员可以先核实来源，再决定如何处理。如果退出码为零且没有输出，则表示所检查的文件均未匹配，或目录为空。退出码非零表示审核未完成。输出中包含本地路径，请限制访问权限。

## 一次查询两个哈希值

在 `clients/python` 目录中运行以下代码。两个测试字符串都在本地生成，只有哈希值会发送给 API。

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

两个示例都会访问公开服务。同一 IP 地址的请求之间请至少间隔 10 秒。如需离线运行，请参阅[本地测试](../CONTRIBUTING.zh-CN.md)。
