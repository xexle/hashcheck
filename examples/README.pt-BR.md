# Exemplos de integração

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início](../README.pt-BR.md)

## Revisar arquivos recebidos

Na raiz do repositório, substitua `./uploads` por um diretório local que você tem autorização para verificar.

```sh
python3 examples/review.py ./uploads
```

O script [review.py](review.py) usa o [cliente Python](../clients/python/README.pt-BR.md) e gera uma linha JSON para cada correspondência. O exemplo de saída usa nomes de arquivos e resultados fictícios.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

O script mantém os arquivos intactos. Um moderador pode investigar a origem antes de tomar qualquer medida. Se o código de saída for zero e não houver saída, a verificação não encontrou correspondências nos arquivos analisados ou o diretório está vazio. Um código diferente de zero indica que a verificação está incompleta. Proteja a saída, pois ela contém caminhos locais.

## Verificar dois hashes em uma única operação

Execute o código em `clients/python`. As duas strings de teste são criadas localmente. Somente os hashes são enviados à API.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Os dois exemplos usam o serviço público. Aguarde pelo menos 10 segundos entre solicitações do mesmo IP. Para trabalhar sem conexão, consulte os [testes locais](../CONTRIBUTING.pt-BR.md).
