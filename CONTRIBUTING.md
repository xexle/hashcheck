# Contributing

Use synthetic data and include a reproducible test for changes to request or response handling. Preserve the shared commands, the source codes and the distinction between a failed check and a missing record. Update the English and Russian guides together.

## Local tests

Run from the repository root on macOS or Linux with Python 3.10+ and the [toolchains for your clients](README.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Pass any combination of `python javascript typescript php bash go java rust csharp` to `tests/run.sh`, or omit the names to run all nine. The runner checks a temporary directory and a loopback HTTP fixture. Each test includes a real ten-second pause. The fixture sets `HASHCHECK_TEST_PORT` for child commands only. Leave that variable unset for normal use.

The tests do not contact Xexle. Builds may fetch tools and dependencies. To validate the schema in a virtual environment, install `openapi-spec-validator==0.9.0` and run `openapi-spec-validator openapi/openapi.yaml`.

For security issues use the [private reporting channel](SECURITY.md). Do not post real files, private hashes, credentials or personal data.

## Как внести изменения

Используйте искусственные данные. При изменениях обработки запросов и ответов добавьте воспроизводимый тест. Сохраняйте общие команды, значения кодов и различие между ошибкой и отсутствием записи. Обновляйте руководства на обоих языках.

Выполните команды выше из корня проекта на macOS или Linux с Python 3.10+. После `bash tests/run.sh` можно перечислить нужные языки. Без аргументов пройдут все девять проверок. Для каждого языка есть реальная пауза в десять секунд. Сборка может скачивать зависимости. Запросы проверки идут на локальный сервер. Для обычной работы оставьте `HASHCHECK_TEST_PORT` незаданной.

Проверка OpenAPI в виртуальном окружении требует `openapi-spec-validator==0.9.0`. Команда запуска — `openapi-spec-validator openapi/openapi.yaml`. О проблемах безопасности сообщайте [приватно](SECURITY.md).
