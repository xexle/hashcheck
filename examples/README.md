# Integration examples

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Home](../README.md)

## Review incoming files

From the repository root, replace `./uploads` with a local directory you are allowed to check.

```sh
python3 examples/review.py ./uploads
```

[review.py](review.py) uses the [Python client](../clients/python/README.md) and emits one JSON line for each match. Example output with invented file names and results follows.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

The script keeps the files untouched. A moderator can investigate the source before acting. Exit code zero and no output means no matches among the checked files or an empty directory. A nonzero exit means the review is incomplete. Protect the output because it contains local paths.

## Check two digests in one operation

Run from `clients/python`. Both test strings are created locally. Only their digests go to the API.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Each example uses the public service. Allow ten seconds between requests from the same IP. For an offline alternative see [local tests](../CONTRIBUTING.md).
