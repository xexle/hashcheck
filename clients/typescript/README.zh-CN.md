# 适用于 TypeScript 的 HashCheck

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

使用原生支持 TypeScript 的 Node.js 24.3 或更高版本。请将本目录与 [javascript](../javascript/README.zh-CN.md) 目录放在同一级，以便两个客户端共用网络传输、输入验证和文件处理逻辑。无需构建或安装运行时依赖包。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

将模块保存到 [hashcheck.mts](hashcheck.mts) 所在的目录。

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` 返回本地路径、带类型的代码和[来源标签](../../docs/zh-CN/response-codes.md)。请求失败时，Promise 会被拒绝。只需数字代码时，请使用 `checkFile`。[共用的 Node.js 方法](../javascript/README.zh-CN.md) `checkHashes` 和 `checkDirectory` 分别支持批量查询和递归目录检查。

如已在本地安装 TypeScript 5.9 或更高版本，还可运行类型检查。

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
