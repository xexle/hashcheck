# Limites de requisições

[English](../limits.md) · [简体中文](../zh-CN/limits.md) · [Español](../es/limits.md) · **Português** · [Deutsch](../de/limits.md) · [Français](../fr/limits.md) · [Русский](../ru/limits.md) · [한국어](../ko/limits.md)

[Início](../../README.pt-BR.md) · [Limites atuais do serviço](https://hashcheck.xexle.com/api?lang=pt)

| Operação | Hashes válidos por requisição | Intervalo mínimo |
| --- | ---: | --- |
| Consultas pelo site e pela API, em conjunto | 100 | 10 segundos por IP |
| [Denúncia pelo formulário público](https://hashcheck.xexle.com/add?lang=pt) | 3 | 15 minutos por IP |
| [Envio por validador autorizado](validators.md) | 10.000 | 5 segundos |

Para consultar 215 hashes distintos, envie 100, aguarde pelo menos 10 segundos, envie mais 100, aguarde o mesmo intervalo e envie os 15 restantes. Os clientes fazem isso automaticamente em uma única chamada. Eles mantêm os caminhos dos arquivos e os resultados na memória. Divida diretórios muito grandes em tarefas menores.

As chamadas, os processos e as pessoas que usam o mesmo IP público compartilham o limite de consultas. Se necessário, use uma fila compartilhada. Quando o serviço pedir que você aguarde, respeite o intervalo indicado. Não insista em requisições bloqueadas. Para integrações de maior volume, entre em contato com o [suporte](https://xexle.com/contact).
