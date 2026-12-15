# Como contribuir

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [Español](CONTRIBUTING.es.md) · **Português** · [Deutsch](CONTRIBUTING.de.md) · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

Use dados sintéticos. Ao alterar o processamento de requisições ou respostas, inclua um teste reproduzível. Preserve os comandos comuns, os códigos de origem e a distinção entre falha na consulta e ausência de registro. Atualize as oito versões da documentação em conjunto.

## Testes locais

Execute os comandos na raiz do projeto no macOS ou Linux. Você precisa do Python 3.10 ou mais recente e das [ferramentas dos clientes escolhidos](README.pt-BR.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Passe para `tests/run.sh` um ou mais nomes da lista `python javascript typescript php bash go java rust csharp`. Sem argumentos, o script testa os nove clientes. Os testes usam uma pasta temporária e um servidor HTTP local. Cada cliente aguarda dez segundos reais entre os lotes. O script define `HASHCHECK_TEST_PORT` apenas nos processos filhos. Deixe a variável sem definição durante o uso normal.

Os testes não acessam a Xexle. A compilação pode baixar ferramentas e dependências. Para validar a especificação, instale `openapi-spec-validator==0.9.0` em um ambiente virtual e execute `openapi-spec-validator openapi/openapi.yaml`.

Para problemas de segurança, use o [canal privado](SECURITY.pt-BR.md). Não publique arquivos reais, hashes privados, credenciais ou dados pessoais.
