# Como interpretar correspondências

[English](../response-codes.md) · [简体中文](../zh-CN/response-codes.md) · [Español](../es/response-codes.md) · **Português** · [Deutsch](../de/response-codes.md) · [Français](../fr/response-codes.md) · [Русский](../ru/response-codes.md) · [한국어](../ko/response-codes.md)

[Início](../../README.pt-BR.md) · [API](api.md)

A consulta compara o SHA-256 calculado a partir dos bytes exatos do arquivo. O código identifica a origem do registro.

| Código | Rótulo no cliente | Interpretação sugerida |
| --- | --- | --- |
| 0 | `not_found` | Nenhum registro encontrado. Prossiga com as verificações de segurança habituais. |
| 1 | `service_listed` | Há um registro na lista da Xexle. Analise-o de acordo com sua política. |
| 2 | `validator_submitted` | Um validador autorizado forneceu o registro. Analise o contexto. |
| 3 | `user_reported` | Denúncia não verificada. Exija uma análise independente. |

Se o mesmo hash constar em várias fontes, o serviço retornará um único código na ordem de prioridade **1 → 2 → 3**. Os números identificam a fonte e não indicam o grau de gravidade.

Por exemplo, se um usuário e um validador enviarem o mesmo hash, o resultado será `2`. Uma correspondência, por si só, não comprova que o arquivo seja ilegal nem que alguém tenha cometido uma infração. Nunca use denúncias de usuários como uma lista de bloqueio verificada. Se a consulta falhar, o resultado continuará indefinido. O código `0` só aparece explicitamente no modo completo.

Esses significados se aplicam apenas a `/api/check`. No [envio de registros](validators.md), os códigos indicam o resultado da gravação.
