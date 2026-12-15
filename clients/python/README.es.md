# Python

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa Python 3.10 o posterior. No necesitas dependencias adicionales.

## Ejecución desde este directorio

```sh
python3 xexle_hashcheck.py file README.md
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Ejecuta el ejemplo desde este directorio o copia [xexle_hashcheck.py](xexle_hashcheck.py) en tu aplicación.

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)` calcula el SHA-256 en minúsculas sin conexión. `client.check_hashes([digest, ...])` asocia cada hash en minúsculas con su resultado. `client.check_directory(path)` asocia cada ruta de archivo con su resultado, incluso si hay archivos duplicados. Cada resultado contiene `code` y `source`.

Si la consulta falla, el resultado es **inconcluyente**. Captura `LookupFailure`, `OSError`, `http.client.HTTPException` y `ValueError` al llamar al cliente desde tu aplicación. Consulta el [ejemplo de cola de revisión](../../examples/README.es.md) y su [código fuente](../../examples/review.py).
