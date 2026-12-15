# Cómo contribuir

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · **Español** · [Português](CONTRIBUTING.pt-BR.md) · [Deutsch](CONTRIBUTING.de.md) · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

Usa datos sintéticos. Si cambias la gestión de solicitudes o respuestas, incluye una prueba reproducible. Conserva los comandos comunes, los códigos de origen y la distinción entre una consulta fallida y un registro ausente. Actualiza las ocho versiones de la documentación a la vez.

## Pruebas locales

Ejecuta los comandos desde la raíz del proyecto en macOS o Linux. Necesitas Python 3.10 o posterior y las [herramientas de los clientes elegidos](README.es.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Pasa a `tests/run.sh` uno o varios nombres de la lista `python javascript typescript php bash go java rust csharp`. Omite los nombres para probar los nueve clientes. Las pruebas usan una carpeta temporal y un servidor HTTP local. Cada cliente espera diez segundos reales entre lotes. El script define `HASHCHECK_TEST_PORT` solo para los subprocesos. Deja la variable sin definir durante el uso normal.

Las pruebas no se conectan a Xexle. La compilación puede descargar herramientas y dependencias. Para validar la especificación, instala `openapi-spec-validator==0.9.0` en un entorno virtual y ejecuta `openapi-spec-validator openapi/openapi.yaml`.

Para problemas de seguridad, usa el [canal privado](SECURITY.es.md). No publiques archivos reales, hashes privados, credenciales ni datos personales.
