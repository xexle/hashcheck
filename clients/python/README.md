# Python

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Python 3.10 or newer. No dependencies. Run from this folder or copy
`xexle_hashcheck.py` into your application.

```sh
python3 xexle_hashcheck.py file README.md
```

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

- `hash_file(path)` computes a lowercase SHA-256 digest offline.
- `client.check_hashes([digest, ...])` maps lowercase digests to results.
- `client.check_directory(path)` maps file paths to results, including duplicates.

A reported failure is **inconclusive**. Catch `LookupFailure`, `OSError`,
`http.client.HTTPException` and `ValueError` at your application boundary.
See the [review queue example](../../examples/review.py) and [limits](../../docs/limits.md).
