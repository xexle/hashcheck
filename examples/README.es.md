# Ejemplos de integración

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio](../README.es.md)

## Revisar archivos entrantes

Desde la raíz del repositorio, sustituye `./uploads` por un directorio local que tengas permiso para comprobar.

```sh
python3 examples/review.py ./uploads
```

[review.py](review.py) utiliza el [cliente de Python](../clients/python/README.es.md) y genera una línea JSON por cada coincidencia. Este ejemplo de salida utiliza nombres de archivo y resultados ficticios.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

El programa deja los archivos intactos. Un moderador puede investigar la fuente antes de tomar medidas. Si el código de salida es cero y no hay resultados, no se encontraron coincidencias entre los archivos comprobados o el directorio está vacío. Un código distinto de cero indica que la revisión está incompleta. Protege la salida porque contiene rutas locales.

## Comprobar dos hashes en una sola operación

Ejecuta el código desde `clients/python`. Ambas cadenas de prueba se crean localmente. Solo se envían sus hashes a la API.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Ambos ejemplos utilizan el servicio público. Deja pasar al menos 10 segundos entre solicitudes desde una misma IP. Para trabajar sin conexión, consulta las [pruebas locales](../CONTRIBUTING.es.md).
