# Perguntas frequentes

[English](../faq.md) · [简体中文](../zh-CN/faq.md) · [Español](../es/faq.md) · **Português** · [Deutsch](../de/faq.md) · [Français](../fr/faq.md) · [Русский](../ru/faq.md) · [한국어](../ko/faq.md)

[Início](../../README.pt-BR.md) · [Perguntas frequentes do serviço](https://hashcheck.xexle.com/faq?lang=pt)

## Preciso de uma chave ou de uma conta paga?

A consulta pública é gratuita e dispensa chave de API. A [inclusão automática de registros](validators.md) exige aprovação prévia.

## Posso usar o nome do arquivo, MD5 ou um hash perceptual?

Calcule o SHA-256 dos bytes do arquivo. Renomear o arquivo não altera o hash. O HashCheck procura correspondências exatas e não avalia a semelhança entre arquivos.

## Por que a resposta veio vazia?

Por padrão, a consulta só retorna correspondências. Confira primeiro `status` e `message`. Para obter um resultado explícito para cada hash, envie `include_missing=1` e compare as chaves recebidas com as entradas. Consulte os [erros da API](api.md).

## Uma correspondência justifica o bloqueio de um usuário?

Uma correspondência indica que há um registro. Analise a origem, o contexto e as regras da sua plataforma. As denúncias enviadas por usuários não foram verificadas. A ausência de um registro também não garante a segurança do arquivo.

## Posso testar sem me conectar ao HashCheck?

Sim. [Execute os testes de contrato](../../CONTRIBUTING.pt-BR.md) com um servidor local e dados sintéticos. Os comandos habituais do cliente usam o serviço on-line.

## Como informo que um registro está incorreto?

Entre em contato com o [suporte da Xexle](https://xexle.com/contact). Evite publicar hashes, tokens ou detalhes do caso em discussões públicas.
