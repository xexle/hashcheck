# Validadores de confianza

[English](../validators.md) · [简体中文](../zh-CN/validators.md) · **Español** · [Português](../pt-BR/validators.md) · [Deutsch](../de/validators.md) · [Français](../fr/validators.md) · [Русский](../ru/validators.md) · [한국어](../ko/validators.md)

[Inicio](../../README.es.md) · [Requisitos](https://hashcheck.xexle.com/validators?lang=es)

Un validador tiene autorización para enviar registros. Para solicitar acceso, ponte en contacto con el [equipo de soporte de Xexle](https://xexle.com/contact). Describe tu organización, la finalidad del envío, los derechos que tienes sobre los datos y el volumen previsto. Nunca incluyas credenciales en la solicitud. Las consultas públicas no requieren token.

## Envío de registros

Envía únicamente registros que tengas derecho a tratar y compartir. El [formulario público](https://hashcheck.xexle.com/add?lang=es) admite hasta tres avisos sin verificar cada 15 minutos por IP. Los envíos automatizados requieren autorización y un token. Los clientes de este proyecto solo consultan hashes.

Desde un servidor de confianza, envía por HTTPS una solicitud POST a `https://hashcheck.xexle.com/api/add` con los siguientes campos de formulario.

| Campo | Significado |
| --- | --- |
| `validator` | Token vigente y no vacío, obtenido de un almacenamiento seguro |
| `hashes` | Hashes SHA-256 separados por comas, hasta 10 000 por solicitud |

Espera al menos cinco segundos entre envíos. Si el token está vacío, cancela la solicitud antes de enviarla. Al omitir el token se activa el flujo de envío de usuarios. Comprueba `status`, `message` y cada entrada de `data`. Aquí `1` indica que se guardó el registro y `0` indica un fallo. Aunque falle el lote, es posible que se hayan guardado algunos registros. Revisa los resultados individuales antes de volver a intentarlo.

## Rotación del token

Desde un servidor de confianza, envía una solicitud POST a `https://hashcheck.xexle.com/api/renew-validator` con el token vigente en el campo de formulario `validator`. Esta operación cambia las credenciales. Si tiene éxito, `data.validator` devuelve el nuevo token una sola vez. Guárdalo de inmediato. El campo `data.key` contiene su huella SHA-256. Comprueba que `data.old_key_removed` sea igual a `1`. Si vale `0` o se pierde la respuesta, detente y contacta con el equipo de soporte antes de reintentar la operación.

Por compatibilidad, ambos métodos de escritura también admiten GET. Mantén las credenciales fuera de las URL, navegadores, repositorios, transcripciones y registros de actividad. La [definición de OpenAPI](../../openapi/openapi.yaml) describe las operaciones POST recomendadas para la escritura. Nunca las pruebes con un token real en un explorador público de API.
