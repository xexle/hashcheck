# 查询 API

[English](../api.md) · **简体中文** · [Español](../es/api.md) · [Português](../pt-BR/api.md) · [Deutsch](../de/api.md) · [Français](../fr/api.md) · [Русский](../ru/api.md) · [한국어](../ko/api.md)

[首页](../../README.zh-CN.md) · [OpenAPI](../../openapi/openapi.yaml) · [服务文档](https://hashcheck.xexle.com/api?lang=zh)

查询地址为 `https://hashcheck.xexle.com/api/check`。公开查询免费，无需身份验证。可通过 GET 查询参数或 POST 表单字段传递数据。建议使用 POST，避免哈希值出现在 URL 中。请提交表单，服务不支持 JSON 请求体。

## 请求

以下命令会发出真实请求，查询三个字节 `abc` 的 SHA-256 哈希值。

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| 字段 | 必填 | 值 |
| --- | --- | --- |
| `hashes` | 是 | 1 至 100 个 SHA-256 哈希值，每个由 64 个十六进制字符组成，用英文逗号分隔。 |
| `include_missing` | 否 | 设为 `1` 时，服务会为每个接受的哈希值返回明确的代码。默认仅返回匹配项。 |
| `found_only` | 否 | 旧版参数。设为 `0` 也会返回完整结果。建议使用 `include_missing=1`。 |

服务也接受空白字符和英文分号作为分隔符。它会将哈希值转换为小写，跳过无效项，去除重复项，并在达到上限时停止处理。请先验证所有输入，将较长的列表分批提交。请勿混用表单字段和 URL 查询参数。传入 `include_missing=1` 或 `found_only=0` 即可获取完整结果。

## 响应

以下示例展示了未找到对应哈希值时的完整响应。服务中的记录可能发生变化。

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

`data` 对象将每个返回的哈希值映射到对应的[来源代码](response-codes.md)。在默认模式下，查询完成且没有匹配项时，服务会返回 `{"status":true,"data":{}}`。

## 错误和限制

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. 如果发生网络故障、HTTP 状态码表示失败或 JSON 无效，请停止处理。
2. 确认 `status` 为布尔值 `true`。即使该值为真，只要 `message` 非空，就应视为查询未完成。输入无效、触发频率限制或访问被阻止时，服务都可能返回这种响应。
3. 在完整模式下，确认每个请求的哈希值都对应一个 0 到 3 之间的整数。缺少任何一项都表示查询未完成。
4. 遵守[请求间隔](limits.md)。如果访问被拒绝，请停止请求。出错时无法判断是否存在匹配项。

这些示例仅执行只读查询。[验证者 API](validators.md) 介绍了如何提交记录和更新令牌。
