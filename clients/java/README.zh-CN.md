# Java

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用 JDK 17 或更高版本。在 macOS 或 Linux 上，在当前目录运行 `sh build.sh`。脚本使用 curl 从 Maven Central 下载 Gson 2.13.2，通过 shasum 验证其 SHA-256，然后编译客户端。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

若要在其他项目中使用，请将 [HashCheck.java](HashCheck.java) 复制到 `com.xexle.hashcheck` 包中，并添加依赖项 `com.google.code.gson:gson:2.13.2`。

```java
import com.xexle.hashcheck.HashCheck;
import java.nio.file.Path;

class Example {
    public static void main(String[] args) throws Exception {
        var client = new HashCheck();
        int code = client.checkFile(Path.of("example.bin"));
        System.out.println(HashCheck.source(code));
    }
}
```

`checkHashes(Collection<String>)` 返回以小写哈希值为键的结果代码。`checkDirectory(Path)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`HashCheck.hashFile(Path)` 仅在本地计算 SHA-256，不发送请求。

出现异常时，应将本次查询视为失败。
