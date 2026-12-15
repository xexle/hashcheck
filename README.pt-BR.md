<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Consulte se a Xexle tem um registro de um arquivo sem fazer upload dele.** Os clientes calculam o SHA-256 no seu dispositivo e enviam apenas o hash. A consulta pública é gratuita e dispensa chave de API.

[Início rápido](docs/pt-BR/quick-start.md) · [Referência da API](docs/pt-BR/api.md) · [OpenAPI](openapi/openapi.yaml) · [Consulta on-line](https://hashcheck.xexle.com/?lang=pt)

## Primeira consulta

Na raiz do projeto, execute o comando abaixo para verificar um arquivo local. Basta ter o Python 3.10 ou mais recente. Não é preciso instalar outros pacotes.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Por exemplo, `{"README.md": 0}` indica que a consulta foi concluída e o hash não foi encontrado. O resultado pode mudar. Aguarde pelo menos **10 segundos entre consultas** do mesmo IP, inclusive ao usar o formulário do site.

## Escolha um cliente

Cada pasta contém uma biblioteca e um exemplo de linha de comando. Selecione uma linguagem para ver os requisitos e um exemplo de integração.

| Cliente | Requisitos | Cliente | Requisitos |
| --- | --- | --- | --- |
| [Python](clients/python/README.pt-BR.md) | Python 3.10+ | [Go](clients/go/README.pt-BR.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.pt-BR.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.pt-BR.md) | Node.js 24.3+ |
| [PHP](clients/php/README.pt-BR.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.pt-BR.md) | .NET 10 |
| [Java](clients/java/README.pt-BR.md) | JDK 17+, Gson | [Rust](clients/rust/README.pt-BR.md) | Rust estável e Cargo |
| [Bash](clients/bash/README.pt-BR.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/pt-BR/api.md) | Qualquer cliente HTTPS |

Para verificar uma pasta de arquivos enviados por usuários, use `dir CAMINHO`. Os clientes consultam cada hash distinto uma única vez, em lotes de até 100, e associam os resultados aos caminhos locais. Você pode [criar uma fila de revisão](examples/README.pt-BR.md) sem mover ou excluir arquivos.

## Como interpretar o resultado

| Código | Origem | Significado |
| --- | --- | --- |
| `0` | `not_found` | Nenhum registro foi encontrado. Isso não garante a segurança do arquivo. |
| `1` | `service_listed` | O hash consta na lista da Xexle. |
| `2` | `validator_submitted` | Um validador autorizado enviou o registro. |
| `3` | `user_reported` | Um usuário enviou uma denúncia que ainda não foi verificada. |

Uma correspondência por si só não prova que o arquivo seja nocivo ou ilegal. Analise [a origem e o contexto](docs/pt-BR/response-codes.md) antes de tomar uma decisão. **Se a consulta falhar, o resultado é desconhecido.** Nunca converta um erro no código `0`.

## Integração

- [API de consulta](docs/pt-BR/api.md) · [Limites de requisições](docs/pt-BR/limits.md) · [Exemplos](examples/README.pt-BR.md) · [Guia para assistentes de IA](ai/integration.pt-BR.md)
- [Acesso de validadores](docs/pt-BR/validators.md) · [Privacidade](docs/pt-BR/privacy.md) · [Perguntas frequentes](docs/pt-BR/faq.md) · [Suporte](https://xexle.com/contact)
- [Contribuições e testes locais](CONTRIBUTING.pt-BR.md) · [Segurança](SECURITY.pt-BR.md) · [Histórico de alterações](CHANGELOG.pt-BR.md)

© 2026 Xexle. A [licença MIT](LICENSE) cobre os clientes e a documentação que os acompanha. O serviço on-line tem seus próprios [termos de uso](https://hashcheck.xexle.com/terms?lang=pt).
