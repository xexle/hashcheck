# HashCheck for Node.js

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use Node.js 24.3 or later. The client uses built-in modules and needs no npm packages. Run these commands from this directory, replacing the paths with your own.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

Each command sends a separate lookup. Allow ten seconds between requests from the same IP. The CLI prints a JSON object keyed by digest for `hash` and by local path for `file` or `dir`. Errors go to stderr with a nonzero exit code.

## Use in a module

Copy [hashcheck.mjs](hashcheck.mjs) beside your application module.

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

- `hashFile(path)` is a separate export. It computes SHA-256 locally without a request.
- `client.checkHashes([digest, ...])` returns codes keyed by lowercase SHA-256.
- `client.checkDirectory(path)` returns codes keyed by file path. It descends into subdirectories and skips symbolic links.
- Only digests leave your machine. Each call sends at most 100 distinct digests per batch and waits ten seconds between batches.

See [result codes](../../docs/response-codes.md) before using matches in a moderation decision.
