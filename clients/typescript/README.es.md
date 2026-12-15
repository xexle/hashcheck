# HashCheck para TypeScript

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa Node.js 24.3 o posterior con soporte nativo para TypeScript. Mantén este directorio junto a [javascript](../javascript/README.es.md) para que ambos clientes compartan el transporte de red, la validación y el manejo de archivos. No hace falta compilar ni instalar paquetes en tiempo de ejecución.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Guarda tu módulo en el mismo directorio que [hashcheck.mts](hashcheck.mts).

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` devuelve la ruta local, un código tipado y una [etiqueta de origen](../../docs/es/response-codes.md). Si falla la solicitud, se rechaza la promesa. Usa `checkFile` si solo necesitas el código numérico. Los [métodos compartidos de Node.js](../javascript/README.es.md) `checkHashes` y `checkDirectory` permiten consultar varios hashes y recorrer directorios de forma recursiva, respectivamente.

Si tienes TypeScript 5.9 o posterior instalado localmente, puedes comprobar los tipos con este comando.

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
