# C# / .NET

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用 .NET 10 SDK。在当前目录运行 `dotnet build -c Release`。在 macOS 和 Linux 上，客户端使用系统工具 `test` 区分空文件和命名管道。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

在另一个 .NET 10 项目中添加对 [HashCheck.csproj](HashCheck.csproj) 的项目引用。

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` 返回以小写哈希值为键的结果代码。`CheckDirectoryAsync(string)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`HashCheck.HashFileAsync(string)` 仅在本地计算 SHA-256，不发送请求。

所有异步方法都接受取消令牌。抛出异常时，应将本次查询视为失败。
