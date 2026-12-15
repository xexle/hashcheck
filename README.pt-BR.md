<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — API de consulta de hashes SHA-256 para moderação de conteúdo

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**O Xexle HashCheck é uma API gratuita que permite verificar se o hash SHA-256 de um arquivo consta nos registros da Xexle.** Os nove clientes calculam os hashes localmente. Os arquivos, os nomes e os caminhos permanecem no seu dispositivo. As consultas públicas dispensam chave de API.

Você pode verificar um arquivo, um diretório ou até **100 hashes SHA-256 por requisição**. Para cada correspondência, o HashCheck informa a origem do registro. Com essa informação, a equipe de moderação pode decidir quais arquivos enviados precisam de revisão.

[Início rápido](docs/pt-BR/quick-start.md) · [Referência da API](docs/pt-BR/api.md) · [OpenAPI](openapi/openapi.yaml) · [Consulta on-line](https://hashcheck.xexle.com/?lang=pt)

## Primeira consulta

Na raiz do repositório, execute o comando abaixo com o Python 3.10 ou mais recente. Ele envia o hash do arquivo README.md à API pública. Não é preciso instalar pacotes adicionais.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Por exemplo, `{"README.md": 0}` indica que a consulta foi concluída e o hash não foi encontrado. O resultado pode mudar. Aguarde pelo menos **10 segundos entre consultas** do mesmo IP, inclusive ao usar o formulário do site.

## Escolha um cliente

Cada pasta contém uma biblioteca e um exemplo de linha de comando. O [guia de início rápido](docs/pt-BR/quick-start.md) mostra como verificar o mesmo arquivo nas nove linguagens.

| Cliente | Requisitos | Cliente | Requisitos |
| --- | --- | --- | --- |
| [Python](clients/python/README.pt-BR.md) | Python 3.10+ | [Go](clients/go/README.pt-BR.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.pt-BR.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.pt-BR.md) | Node.js 24.3+ |
| [PHP](clients/php/README.pt-BR.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.pt-BR.md) | .NET 10 |
| [Java](clients/java/README.pt-BR.md) | JDK 17+, Gson | [Rust](clients/rust/README.pt-BR.md) | Rust estável e Cargo |
| [Bash](clients/bash/README.pt-BR.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/pt-BR/api.md) | Qualquer cliente HTTPS |

## Como uma plataforma pode usar o HashCheck?

- **Redes sociais.** Verifique a imagem antes de redimensioná-la para uma publicação. Se o hash coincidir com o de um arquivo denunciado por um usuário, [coloque a imagem na fila de revisão](examples/README.pt-BR.md) e informe a origem da denúncia.
- **Serviços de hospedagem de arquivos.** Use `dir PATH` para verificar uma pasta de arquivos enviados. A cada execução, os clientes consultam cada hash distinto uma única vez e associam o resultado a todos os caminhos locais correspondentes. Para 250 arquivos com 80 hashes distintos, basta uma requisição.
- **Aplicativos de mensagens.** Quando um usuário denunciar um anexo, consulte o hash em um dispositivo que já tenha acesso ao arquivo. O moderador pode comparar o resultado com a denúncia sem enviar o anexo ao HashCheck.

## Como interpretar o resultado

A [API de consulta](docs/pt-BR/api.md) retorna um código que identifica a origem de cada correspondência. Se várias fontes tiverem o mesmo hash, a API retornará um único código na ordem de prioridade `1` → `2` → `3`. Esses códigos indicam quem forneceu o registro. Eles não medem o risco.

| Código | Origem | Significado |
| --- | --- | --- |
| `0` | `not_found` | Nenhum registro foi encontrado. Isso não garante a segurança do arquivo. |
| `1` | `service_listed` | O hash consta na lista da Xexle. |
| `2` | `validator_submitted` | Um validador autorizado enviou o registro. |
| `3` | `user_reported` | Um usuário enviou uma denúncia que ainda não foi verificada. |

Uma correspondência por si só não prova que o arquivo seja nocivo ou ilegal. Analise [a origem e o contexto](docs/pt-BR/response-codes.md) antes de tomar uma decisão. **Se a consulta falhar, o resultado é desconhecido.** Nunca converta um erro no código `0`.

## Perguntas frequentes

### O HashCheck consegue encontrar um arquivo renomeado ou editado?

Renomear um arquivo mantém o hash SHA-256 intacto. Comprimir uma imagem novamente ou editar os metadados pode alterar os bytes do arquivo e, portanto, o hash. O HashCheck busca correspondências exatas e não consegue identificar imagens pela semelhança visual.

### O que a API recebe?

Os clientes enviam hashes SHA-256 e uma opção de consulta por HTTPS. O serviço pode ver o endereço IP usado na conexão. Arquivos idênticos têm o mesmo hash. Veja [quais dados saem do seu dispositivo](docs/pt-BR/privacy.md).

### Por que a API retornou um objeto `data` vazio?

Se a consulta for concluída sem correspondências, o objeto `data` ficará vazio. Por padrão, `/api/check` retorna apenas correspondências. Primeiro, confirme que `status` é `true` e que não há mensagens de erro nem avisos para aguardar. Para obter um resultado explícito para cada hash aceito, envie `include_missing=1`. Veja o [exemplo de requisição e resposta](docs/pt-BR/api.md).

### Posso substituir meu detector de malware pelo HashCheck?

Não. O HashCheck usa o hash para buscar registros existentes. Ele não analisa o conteúdo nem o comportamento do arquivo. Mantenha as verificações de malware e os controles de moderação.

## Recursos de integração

No [site oficial do HashCheck](https://hashcheck.xexle.com/?lang=pt), consulte a [documentação da API](https://hashcheck.xexle.com/api?lang=pt), os [exemplos de código](https://hashcheck.xexle.com/libraries?lang=pt) e as [perguntas frequentes sobre o serviço](https://hashcheck.xexle.com/faq?lang=pt).

- [API de consulta](docs/pt-BR/api.md) · [Limites de requisições](docs/pt-BR/limits.md) · [Exemplos](examples/README.pt-BR.md) · [Guia para assistentes de IA](ai/integration.pt-BR.md)
- [Acesso de validadores](docs/pt-BR/validators.md) · [Privacidade](docs/pt-BR/privacy.md) · [Perguntas frequentes](docs/pt-BR/faq.md) · [Suporte](https://xexle.com/contact)
- [Contribuições e testes locais](CONTRIBUTING.pt-BR.md) · [Segurança](SECURITY.pt-BR.md) · [Histórico de alterações](CHANGELOG.pt-BR.md)

© 2026 Xexle. A [licença MIT](LICENSE) cobre os clientes e a documentação que os acompanha. O serviço on-line tem seus próprios [termos de uso](https://hashcheck.xexle.com/terms?lang=pt).
