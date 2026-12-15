<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Consulta si Xexle tiene un registro de un archivo sin subirlo.** Los clientes calculan el SHA-256 en tu dispositivo y solo envían el hash. Las consultas públicas son gratuitas y no requieren una clave de API.

[Inicio rápido](docs/es/quick-start.md) · [Referencia de la API](docs/es/api.md) · [OpenAPI](openapi/openapi.yaml) · [Consulta en línea](https://hashcheck.xexle.com/?lang=es)

## Primera consulta

Ejecuta este comando desde la raíz del proyecto para comprobar un archivo local. Basta con Python 3.10 o posterior, sin paquetes adicionales.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Por ejemplo, `{"README.md": 0}` indica que la consulta terminó y no se encontró el hash. El resultado puede cambiar. Deja al menos **10 segundos entre consultas** desde la misma IP, incluidas las del formulario web.

## Elige un cliente

Cada carpeta contiene una biblioteca y un ejemplo de línea de comandos. Selecciona un lenguaje para ver los requisitos y un ejemplo de integración.

| Cliente | Requisitos | Cliente | Requisitos |
| --- | --- | --- | --- |
| [Python](clients/python/README.es.md) | Python 3.10+ | [Go](clients/go/README.es.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.es.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.es.md) | Node.js 24.3+ |
| [PHP](clients/php/README.es.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.es.md) | .NET 10 |
| [Java](clients/java/README.es.md) | JDK 17+, Gson | [Rust](clients/rust/README.es.md) | Rust estable y Cargo |
| [Bash](clients/bash/README.es.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/es/api.md) | Cualquier cliente HTTPS |

Para comprobar una carpeta de archivos subidos por usuarios, usa `dir RUTA`. Los clientes consultan cada hash distinto una sola vez en lotes de hasta 100 y asocian los resultados a las rutas locales. Puedes [crear una cola de revisión](examples/README.es.md) sin mover ni borrar archivos.

## Cómo interpretar el resultado

| Código | Fuente | Significado |
| --- | --- | --- |
| `0` | `not_found` | No se encontró ningún registro. Esto no garantiza que el archivo sea seguro. |
| `1` | `service_listed` | La lista de Xexle contiene el hash. |
| `2` | `validator_submitted` | Un validador autorizado envió el registro. |
| `3` | `user_reported` | Un usuario envió un aviso que aún no se ha verificado. |

Una coincidencia por sí sola no demuestra que el archivo sea dañino o ilegal. Revisa [la fuente y el contexto](docs/es/response-codes.md) antes de actuar. **Si falla la consulta, el resultado es desconocido.** Nunca conviertas un error en el código `0`.

## Integración

- [API de consulta](docs/es/api.md) · [Límites](docs/es/limits.md) · [Ejemplos](examples/README.es.md) · [Guía para asistentes de IA](ai/integration.es.md)
- [Acceso para validadores](docs/es/validators.md) · [Privacidad](docs/es/privacy.md) · [Preguntas frecuentes](docs/es/faq.md) · [Soporte](https://xexle.com/contact)
- [Contribuciones y pruebas locales](CONTRIBUTING.es.md) · [Seguridad](SECURITY.es.md) · [Historial de cambios](CHANGELOG.es.md)

© 2026 Xexle. El software cliente y su documentación se distribuyen bajo la [licencia MIT](LICENSE). El servicio en línea tiene sus propias [condiciones de uso](https://hashcheck.xexle.com/terms?lang=es).
