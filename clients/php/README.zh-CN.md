# 适用于 PHP 的 HashCheck

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用启用了 cURL 扩展的 PHP 8.1 或更高版本。无需安装 Composer 包。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

将 [HashCheck.php](HashCheck.php) 复制到脚本所在的目录。

```php
<?php

use Xexle\HashCheck;

require_once __DIR__ . '/HashCheck.php';

$client = new HashCheck();
try {
    $code = $client->checkFile(__DIR__ . '/example.bin');
    echo $code, ' ', HashCheck::SOURCES[$code], PHP_EOL;
} catch (Throwable $error) {
    error_log('HashCheck lookup incomplete');
}
```

`$client->checkHashes([$digest, ...])` 返回以小写哈希值为键的结果代码。`$client->checkDirectory($path)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`HashCheck::hashFile($path)` 仅在本地计算 SHA-256，不发送请求。

批量查询返回关联数组。目录检查会递归处理普通文件并跳过符号链接。建议将大型任务放在 Web 请求之外的后台进程中运行。处理匹配项之前，请先了解[各代码的含义](../../docs/zh-CN/response-codes.md)。
