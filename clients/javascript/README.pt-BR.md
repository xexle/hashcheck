# HashCheck para Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use Node.js 24.3 ou superior. O cliente usa módulos nativos e dispensa pacotes do npm.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

Copie [hashcheck.mjs](hashcheck.mjs) para o mesmo diretório do módulo da sua aplicação.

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

`client.checkHashes([digest, ...])` retorna códigos indexados por hash em minúsculas. `client.checkDirectory(path)` retorna códigos por caminho de arquivo, incluindo o diretório informado. `hashFile(path)` calcula o SHA-256 localmente sem enviar uma solicitação.

`hashFile` é uma função exportada separadamente. A consulta percorre os subdiretórios e ignora links simbólicos. Trate erros de chamadas assíncronas com `try/catch`. Confira o [significado dos códigos](../../docs/pt-BR/response-codes.md) antes de usar uma correspondência em uma decisão de moderação.
