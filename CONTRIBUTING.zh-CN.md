# 参与贡献

[English](CONTRIBUTING.md) · **简体中文** · [Español](CONTRIBUTING.es.md) · [Português](CONTRIBUTING.pt-BR.md) · [Deutsch](CONTRIBUTING.de.md) · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

请使用合成数据。修改请求或响应处理逻辑时，请提供可复现的测试。保留通用命令和来源代码的含义，并区分查询失败与未找到记录。请同步更新全部八种语言的文档。

## 本地测试

在 macOS 或 Linux 上准备 Python 3.10 或更高版本以及[所选客户端需要的工具](README.zh-CN.md)，然后在项目根目录运行以下命令。

```sh
python3 tests/docs.py
bash tests/run.sh python
```

可以向 `tests/run.sh` 传入 `python javascript typescript php bash go java rust csharp` 中的一个或多个名称。省略名称即可测试全部九个客户端。测试使用临时目录和本地 HTTP 服务器，每个客户端在两批请求之间实际等待 10 秒。测试脚本只为子进程设置 `HASHCHECK_TEST_PORT`。正常使用时请勿设置该变量。

测试不会访问 Xexle 服务。构建过程中可能会下载工具和依赖项。要验证规范，请在虚拟环境中安装 `openapi-spec-validator==0.9.0` 并运行 `openapi-spec-validator openapi/openapi.yaml`。

发现安全问题时，请通过[私密渠道报告](SECURITY.zh-CN.md)。请勿公开真实文件、非公开哈希值、凭据或个人数据。
