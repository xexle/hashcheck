# Inicio rápido

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · **Español** · [Português](../pt-BR/quick-start.md) · [Deutsch](../de/quick-start.md) · [Français](../fr/quick-start.md) · [Русский](../ru/quick-start.md) · [한국어](../ko/quick-start.md)

[Inicio](../../README.es.md)

## Comprobar un archivo

Abre la carpeta del proyecto y elige **un solo comando**. Todos los ejemplos comprueban el mismo archivo README local y envían una solicitud real a HashCheck. Para probar los clientes sin enviar hashes al servicio, utiliza las [pruebas locales](../../CONTRIBUTING.es.md).

| Lenguaje | Comando desde la raíz del repositorio |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

Los comandos funcionan en macOS y Linux. Java y Rust pueden descargar dependencias durante la primera compilación. TypeScript utiliza el módulo del directorio contiguo de JavaScript. Consulta los [requisitos](../../README.es.md).

## Cambiar la entrada

Sustituye `file README.md` al final del comando por una de las siguientes opciones.

- `hash DIGEST [DIGEST ...]` comprueba hashes SHA-256 de 64 caracteres hexadecimales. Las claves de la respuesta son los hashes en minúsculas.
- `file "my file.bin"` comprueba un archivo normal. La clave de la respuesta es la ruta local.
- `dir ./uploads` comprueba los archivos normales del directorio y sus subdirectorios, omitiendo los enlaces simbólicos. Si el directorio está vacío, devuelve `{}` sin enviar ninguna solicitud.

Si la comprobación se completa, el comando imprime un objeto JSON con los [códigos de resultado](response-codes.md). Si falla, escribe un diagnóstico en stderr y termina con un código de salida distinto de cero. Comprueba ese código antes de leer la salida. Ten en cuenta el [límite compartido por IP](limits.md) incluso cuando uses distintos programas.

Para realizar una solicitud HTTP directa, consulta el [ejemplo con curl](api.md). Para usar una biblioteca, consulta los [ejemplos de integración](../../examples/README.es.md).
