# Validadores de confiança

[English](../validators.md) · [简体中文](../zh-CN/validators.md) · [Español](../es/validators.md) · **Português** · [Deutsch](../de/validators.md) · [Français](../fr/validators.md) · [Русский](../ru/validators.md) · [한국어](../ko/validators.md)

[Início](../../README.pt-BR.md) · [Requisitos de acesso](https://hashcheck.xexle.com/validators?lang=pt)

Um validador tem autorização para enviar registros. Para solicitar acesso, entre em contato com o [suporte da Xexle](https://xexle.com/contact). Descreva sua organização, a finalidade do envio, seus direitos sobre os dados e o volume previsto. Nunca inclua credenciais na solicitação de acesso. Consultas públicas dispensam token.

## Envio de registros

Envie apenas registros que você tenha o direito de tratar e compartilhar. O [formulário público](https://hashcheck.xexle.com/add?lang=pt) aceita até três denúncias não verificadas a cada 15 minutos por IP. Envios automatizados exigem aprovação e um token. Os clientes fornecidos neste projeto apenas consultam hashes.

Em um servidor de confiança, envie uma requisição POST via HTTPS para `https://hashcheck.xexle.com/api/add` com os seguintes campos de formulário.

| Campo | Significado |
| --- | --- |
| `validator` | Token atual e não vazio, obtido de um local de armazenamento seguro |
| `hashes` | Hashes SHA-256 separados por vírgulas, até 10.000 por requisição |

Aguarde pelo menos cinco segundos entre envios. Se o token estiver vazio, cancele a requisição antes do envio. A omissão do token ativa o fluxo de envio de usuários. Verifique `status`, `message` e cada entrada de `data`. Aqui, `1` indica que o registro foi gravado e `0` indica falha. Mesmo que o lote falhe, alguns registros podem ter sido gravados. Confira os resultados individuais antes de tentar novamente.

## Rotação do token

Em um servidor de confiança, envie uma requisição POST para `https://hashcheck.xexle.com/api/renew-validator` com o token atual no campo de formulário `validator`. Essa operação altera as credenciais. Em caso de sucesso, o serviço retorna o novo token uma única vez em `data.validator`. Salve-o imediatamente. O campo `data.key` contém a impressão digital SHA-256 do novo token. Confirme que `data.old_key_removed` é igual a `1`. Se o valor for `0` ou se a resposta se perder, interrompa a operação e entre em contato com o suporte antes de tentar novamente.

Por compatibilidade, os dois endpoints de gravação também aceitam GET. Mantenha as credenciais fora de URLs, navegadores, repositórios, transcrições e logs. A [especificação OpenAPI](../../openapi/openapi.yaml) descreve as operações POST recomendadas para gravação. Nunca teste essas operações com um token real em uma ferramenta pública de exploração de APIs.
