# HashCheck para Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa Node.js 24.3 o posterior. El cliente usa módulos integrados y no requiere paquetes de npm.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Copia [hashcheck.mjs](hashcheck.mjs) en el mismo directorio que el módulo de tu aplicación.

```js
import { HashCheck, sources } from "./hashcheck.mjs";

const client = new HashCheck();
try {
  const code = await client.checkFile("./example.bin");
  console.log(code, sources[code]);
} catch (error) {
  console.error("Lookup incomplete", error.message);
}
```

`client.checkHashes([digest, ...])` devuelve códigos indexados por hash en minúsculas. `client.checkDirectory(path)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `hashFile(path)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

`hashFile` se exporta por separado. La comprobación recorre los subdirectorios y omite los enlaces simbólicos. Gestiona los errores de las llamadas asíncronas con `try/catch`. Consulta el [significado de los códigos](../../docs/es/response-codes.md) antes de usar una coincidencia para tomar decisiones de moderación.
