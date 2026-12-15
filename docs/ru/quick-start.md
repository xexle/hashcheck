# Быстрый старт

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · [Español](../es/quick-start.md) · [Português](../pt-BR/quick-start.md) · [Deutsch](../de/quick-start.md) · [Français](../fr/quick-start.md) · **Русский** · [한국어](../ko/quick-start.md)

[Главная](../../README.ru.md)

## Проверка одного файла

Откройте папку проекта. Выберите **одну** команду. Каждая из них проверяет один и тот же README и отправляет реальный запрос в HashCheck. Для проверки без отправки хешей в сервис подойдут [локальные тесты](../../CONTRIBUTING.ru.md).

| Язык | Команда из корня проекта |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

Команды рассчитаны на macOS и Linux. При первой сборке Java и Rust могут скачать зависимости. TypeScript использует модуль из соседнего каталога JavaScript. [Требования для каждого языка](../../README.ru.md).

## Как поменять входные данные

Вместо `file README.md` в конце команды укажите один из вариантов.

- `hash DIGEST [DIGEST ...]` проверяет один или несколько SHA-256 из 64 шестнадцатеричных символов. Ключи ответа — хеши в нижнем регистре.
- `file "my file.bin"` проверяет один обычный файл. Ключ ответа — локальный путь.
- `dir ./uploads` проверяет файлы во вложенных папках, пропуская символические ссылки. Для пустой папки возвращается `{}` без обращения к сервису.

При успехе клиент выводит объект JSON с [кодами](response-codes.md). При ошибке он выводит сообщение в stderr и завершается с ненулевым кодом. Проверьте код завершения перед чтением ответа. Учитывайте [общий лимит на IP](limits.md) при запуске из разных программ.

Для прямого запроса есть [пример curl](api.md). Для подключения библиотеки посмотрите [примеры интеграции](../../examples/README.ru.md).
