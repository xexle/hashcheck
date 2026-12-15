# HashCheck para TypeScript

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use Node.js 24.3 ou superior com suporte nativo a TypeScript. Mantenha este diretório ao lado de [javascript](../javascript/README.pt-BR.md) para que os dois clientes compartilhem as funções de rede, validação e manipulação de arquivos. Não é necessário compilar nem instalar pacotes para a execução.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

Salve o módulo no mesmo diretório de [hashcheck.mts](hashcheck.mts).

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` retorna o caminho local, um código tipado e uma [identificação da origem](../../docs/pt-BR/response-codes.md). Se a requisição falhar, a promessa será rejeitada. Para obter apenas o código numérico, use `checkFile`. Os [métodos compartilhados do Node.js](../javascript/README.pt-BR.md) `checkHashes` e `checkDirectory` permitem consultar vários hashes e percorrer diretórios recursivamente, respectivamente.

Se o TypeScript 5.9 ou superior estiver instalado localmente, você poderá verificar os tipos com este comando.

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
