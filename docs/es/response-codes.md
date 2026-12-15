# Cómo interpretar las coincidencias

[English](../response-codes.md) · [简体中文](../zh-CN/response-codes.md) · **Español** · [Português](../pt-BR/response-codes.md) · [Deutsch](../de/response-codes.md) · [Français](../fr/response-codes.md) · [Русский](../ru/response-codes.md) · [한국어](../ko/response-codes.md)

[Inicio](../../README.es.md) · [API](api.md)

La consulta compara el hash SHA-256 calculado a partir de los bytes exactos del archivo. El código identifica el origen del registro.

| Código | Etiqueta del cliente | Interpretación recomendada |
| --- | --- | --- |
| 0 | `not_found` | No se encontró ningún registro. Continúa con las comprobaciones de seguridad habituales. |
| 1 | `service_listed` | Hay un registro en la lista de Xexle. Revísalo según tu política. |
| 2 | `validator_submitted` | Un validador autorizado aportó el registro. Revisa el contexto. |
| 3 | `user_reported` | Aviso sin verificar. Se requiere una revisión independiente. |

Si varias fuentes contienen el mismo hash, el servicio devuelve un solo código en el orden de prioridad **1 → 2 → 3**. Los números identifican la fuente y no indican el nivel de gravedad.

Por ejemplo, si un usuario y un validador enviaron el mismo hash, el resultado es `2`. Una coincidencia por sí sola no demuestra que el archivo sea ilegal ni que alguien haya cometido una infracción. Nunca uses los avisos de usuarios como lista de bloqueo verificada. Si la consulta falla, el resultado queda sin determinar. El código `0` solo se devuelve explícitamente en el modo completo.

Estos significados solo se aplican a `/api/check`. En los [envíos de registros](validators.md), los códigos indican el resultado de la escritura.
