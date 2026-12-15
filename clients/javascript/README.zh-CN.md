# 适用于 Node.js 的 HashCheck

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用 Node.js 24.3 或更高版本。客户端只使用内置模块，无需安装 npm 包。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

将 [hashcheck.mjs](hashcheck.mjs) 复制到应用模块所在的目录。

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

`client.checkHashes([digest, ...])` 返回以小写哈希值为键的结果代码。`client.checkDirectory(path)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`hashFile(path)` 仅在本地计算 SHA-256，不发送请求。

`hashFile` 是单独导出的函数。目录检查会递归遍历子目录并跳过符号链接。异步调用失败时，请用 `try/catch` 处理错误。在根据匹配结果做出审核决定之前，请先了解[各代码的含义](../../docs/zh-CN/response-codes.md)。
