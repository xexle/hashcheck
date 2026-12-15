# Python

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use Python 3.10 ou superior. Não há dependências externas.

## Execução no diretório atual

```sh
python3 xexle_hashcheck.py file README.md
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

Execute o exemplo neste diretório ou copie [xexle_hashcheck.py](xexle_hashcheck.py) para sua aplicação.

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)` calcula o SHA-256 em minúsculas sem usar a rede. `client.check_hashes([digest, ...])` associa cada hash em minúsculas ao resultado. `client.check_directory(path)` associa cada caminho de arquivo ao resultado, inclusive no caso de arquivos duplicados. Cada resultado contém `code` e `source`.

Se a consulta falhar, o resultado é **inconclusivo**. Capture `LookupFailure`, `OSError`, `http.client.HTTPException` e `ValueError` ao chamar o cliente na aplicação. Consulte o [exemplo de fila de revisão](../../examples/README.pt-BR.md) e o [código-fonte](../../examples/review.py).
