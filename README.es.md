<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — API de consulta de hashes SHA-256 para la moderación de contenido

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Xexle HashCheck es una API gratuita que permite comprobar si el hash SHA-256 de un archivo figura en los registros de Xexle.** Los nueve clientes calculan los hashes localmente. Los archivos, sus nombres y sus rutas permanecen en tu dispositivo. Las consultas públicas no requieren una clave de API.

Puedes comprobar un archivo, un directorio o hasta **100 hashes SHA-256 por solicitud**. Para cada coincidencia, HashCheck indica de dónde procede el registro. Con esa información, los moderadores pueden decidir qué archivos subidos necesitan revisión.

[Inicio rápido](docs/es/quick-start.md) · [Referencia de la API](docs/es/api.md) · [OpenAPI](openapi/openapi.yaml) · [Consulta en línea](https://hashcheck.xexle.com/?lang=es)

## Primera consulta

Ejecuta este comando desde la raíz del repositorio con Python 3.10 o posterior. El comando envía el hash del archivo README.md a la API pública. No necesitas paquetes adicionales.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Por ejemplo, `{"README.md": 0}` indica que la consulta terminó y no se encontró el hash. El resultado puede cambiar. Deja al menos **10 segundos entre consultas** desde la misma IP, incluidas las del formulario web.

## Elige un cliente

Cada carpeta contiene una biblioteca y un ejemplo de línea de comandos. La [guía de inicio rápido](docs/es/quick-start.md) muestra cómo comprobar el mismo archivo en los nueve lenguajes.

| Cliente | Requisitos | Cliente | Requisitos |
| --- | --- | --- | --- |
| [Python](clients/python/README.es.md) | Python 3.10+ | [Go](clients/go/README.es.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.es.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.es.md) | Node.js 24.3+ |
| [PHP](clients/php/README.es.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.es.md) | .NET 10 |
| [Java](clients/java/README.es.md) | JDK 17+, Gson | [Rust](clients/rust/README.es.md) | Rust estable y Cargo |
| [Bash](clients/bash/README.es.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/es/api.md) | Cualquier cliente HTTPS |

## ¿Cómo puede una plataforma utilizar HashCheck?

- **Redes sociales.** Comprueba una imagen antes de cambiar su tamaño para publicarla. Si el hash coincide con el de un archivo denunciado por un usuario, [añade la imagen a la cola de revisión](examples/README.es.md) e indica el origen de la denuncia.
- **Servicios de alojamiento de archivos.** Usa `dir PATH` para comprobar una carpeta de archivos subidos. En cada ejecución, los clientes consultan cada hash distinto una sola vez y asocian el resultado a todas las rutas locales correspondientes. Para 250 archivos con 80 hashes distintos basta una sola solicitud.
- **Aplicaciones de mensajería.** Cuando un usuario denuncie un archivo adjunto, consulta su hash desde un dispositivo que ya tenga acceso al archivo. El moderador puede comparar el resultado con la denuncia sin enviar el adjunto a HashCheck.

## Cómo interpretar el resultado

La [API de consulta](docs/es/api.md) devuelve un código que identifica la fuente de cada coincidencia. Si varias fuentes tienen el mismo hash, la API devuelve un solo código según el orden de prioridad `1` → `2` → `3`. Estos códigos indican quién aportó el registro. No miden el riesgo.

| Código | Fuente | Significado |
| --- | --- | --- |
| `0` | `not_found` | No se encontró ningún registro. Esto no garantiza que el archivo sea seguro. |
| `1` | `service_listed` | La lista de Xexle contiene el hash. |
| `2` | `validator_submitted` | Un validador autorizado envió el registro. |
| `3` | `user_reported` | Un usuario envió un aviso que aún no se ha verificado. |

Una coincidencia por sí sola no demuestra que el archivo sea dañino o ilegal. Revisa [la fuente y el contexto](docs/es/response-codes.md) antes de actuar. **Si falla la consulta, el resultado es desconocido.** Nunca conviertas un error en el código `0`.

## Preguntas frecuentes

### ¿Puede HashCheck encontrar un archivo si se ha cambiado su nombre o su contenido?

Cambiar el nombre de un archivo no afecta a su hash SHA-256. Volver a comprimir una imagen o editar sus metadatos puede modificar los bytes del archivo y, por tanto, su hash. HashCheck busca coincidencias exactas y no puede detectar imágenes por su parecido visual.

### ¿Qué recibe la API?

Los clientes envían los hashes SHA-256 y una opción de consulta a través de HTTPS. El servicio puede ver la dirección IP desde la que te conectas. Los archivos idénticos tienen el mismo hash. Consulta [qué datos salen de tu dispositivo](docs/es/privacy.md).

### ¿Por qué la API devolvió un objeto `data` vacío?

Si la consulta se completa sin coincidencias, el objeto `data` estará vacío. De forma predeterminada, `/api/check` solo devuelve coincidencias. Comprueba primero que `status` sea `true` y que no haya ningún mensaje de error o de espera. Para obtener un resultado explícito por cada hash aceptado, envía `include_missing=1`. Consulta el [ejemplo de solicitud y respuesta](docs/es/api.md).

### ¿Puedo sustituir mi detector de malware por HashCheck?

No. HashCheck busca registros existentes a partir del hash. No analiza el contenido ni el comportamiento del archivo. Mantén los análisis de malware y los controles de moderación.

## Recursos de integración

En el [sitio oficial de HashCheck](https://hashcheck.xexle.com/?lang=es) encontrarás la [documentación de la API](https://hashcheck.xexle.com/api?lang=es), [ejemplos de código](https://hashcheck.xexle.com/libraries?lang=es) y [preguntas frecuentes sobre el servicio](https://hashcheck.xexle.com/faq?lang=es).

- [API de consulta](docs/es/api.md) · [Límites](docs/es/limits.md) · [Ejemplos](examples/README.es.md) · [Guía para asistentes de IA](ai/integration.es.md)
- [Acceso para validadores](docs/es/validators.md) · [Privacidad](docs/es/privacy.md) · [Preguntas frecuentes](docs/es/faq.md) · [Soporte](https://xexle.com/contact)
- [Contribuciones y pruebas locales](CONTRIBUTING.es.md) · [Seguridad](SECURITY.es.md) · [Historial de cambios](CHANGELOG.es.md)

© 2026 Xexle. El software cliente y su documentación se distribuyen bajo la [licencia MIT](LICENSE). El servicio en línea tiene sus propias [condiciones de uso](https://hashcheck.xexle.com/terms?lang=es).
