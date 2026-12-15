# HashCheck for TypeScript

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use Node.js 24.3 or later with native TypeScript support. Keep this directory next to [javascript](../javascript/) so both clients share the same transport, validation and file handling. No build step or runtime packages are needed.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

Replace the example paths and allow ten seconds between lookups from one IP. Each command prints a JSON object of numeric codes keyed by digest or file path. A failed lookup exits with an error on stderr.

## Use in a TypeScript module

Save your module alongside [hashcheck.mts](hashcheck.mts).

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` returns the local path, a typed code and a [source label](../../docs/response-codes.md). A failed request rejects the promise. For a numeric code alone, use `checkFile`. The shared [Node.js methods](../javascript/README.md) also support multiple hashes and recursive directories. Only SHA-256 digests are sent.

Optional type check with TypeScript 5.9 or later installed locally

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
