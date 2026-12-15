# API de consulta

[English](../api.md) · [简体中文](../zh-CN/api.md) · **Español** · [Português](../pt-BR/api.md) · [Deutsch](../de/api.md) · [Français](../fr/api.md) · [Русский](../ru/api.md) · [한국어](../ko/api.md)

[Inicio](../../README.es.md) · [OpenAPI](../../openapi/openapi.yaml) · [Documentación del servicio](https://hashcheck.xexle.com/api?lang=es)

La consulta pública en `https://hashcheck.xexle.com/api/check` es gratuita y no requiere autenticación. Acepta parámetros en la URL con GET o campos de formulario con POST. Se recomienda POST para evitar que los hashes aparezcan en la URL. Envía un formulario. El servicio no admite cuerpos JSON.

## Solicitud

Este comando envía una solicitud real para consultar el hash SHA-256 de los tres bytes `abc`.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| Campo | Obligatorio | Valor |
| --- | --- | --- |
| `hashes` | Sí | Entre 1 y 100 hashes SHA-256 de 64 caracteres hexadecimales cada uno, separados por comas. |
| `include_missing` | No | El valor `1` solicita un código explícito para cada hash aceptado. De forma predeterminada solo se devuelven las coincidencias. |
| `found_only` | No | Opción heredada. El valor `0` también solicita resultados completos. Se recomienda `include_missing=1`. |

El servicio también admite espacios en blanco y puntos y coma como separadores. Convierte los valores a minúsculas, omite las entradas no válidas, elimina duplicados y se detiene al alcanzar el límite. Valida todos los datos antes de enviarlos y divide las listas grandes en lotes. No mezcles campos de formulario y parámetros de la URL. Basta con indicar `include_missing=1` o `found_only=0` para obtener resultados completos.

## Respuesta

Este es un ejemplo de respuesta completa para un hash sin coincidencias. Los registros pueden cambiar.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

El objeto `data` asocia cada hash devuelto con un [código de origen](response-codes.md). En el modo predeterminado, una consulta completada sin coincidencias devuelve `{"status":true,"data":{}}`.

## Errores y límites

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. Detén el proceso si falla la red, el estado HTTP indica un error o el JSON no es válido.
2. Comprueba que `status` tenga el valor booleano `true`. Si `message` contiene texto, considera que la consulta está incompleta incluso si el estado es verdadero. El servicio puede responder así ante datos no válidos, límites de frecuencia o bloqueos de acceso.
3. En el modo completo, comprueba que cada hash solicitado tenga un valor entero entre 0 y 3. Si falta algún resultado, la consulta está incompleta.
4. Respeta el [intervalo entre solicitudes](limits.md). Si se deniega el acceso, detente. Un error no permite concluir que no haya coincidencias.

Los ejemplos solo realizan consultas de lectura. La [API de validadores](validators.md) explica cómo enviar registros y renovar las credenciales.
