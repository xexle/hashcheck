<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

**Узнайте, есть ли хеш в базе Xexle, не загружая сам файл.** Клиент вычисляет SHA-256 на вашем устройстве и передаёт только хеш. Публичная проверка бесплатна, ключ API не нужен.

[Быстрый старт](docs/ru/quick-start.md) · [Справочник API](docs/ru/api.md) · [OpenAPI](openapi/openapi.yaml) · [Онлайн-проверка](https://hashcheck.xexle.com/?lang=ru)

## Первая проверка

Выполните команду из корня проекта. Достаточно Python 3.10 или новее. Дополнительные пакеты не нужны.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Например, `{"README.md": 0}` означает, что проверка прошла и такого хеша в базе нет. Фактический результат может измениться. Между запросами с одного IP выдерживайте **не менее 10 секунд**. Онлайн-форма использует тот же лимит.

## Выберите клиент

В каждой папке лежат библиотека, инструкция и пример запуска. [Команды для всех девяти языков на русском](docs/ru/quick-start.md).

| Клиент | Требования | Клиент | Требования |
| --- | --- | --- | --- |
| [Python](clients/python/README.ru.md) | Python 3.10+ | [Go](clients/go/README.ru.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.ru.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.ru.md) | Node.js 24.3+ |
| [PHP](clients/php/README.ru.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.ru.md) | .NET 10 |
| [Java](clients/java/README.ru.md) | JDK 17+, Gson | [Rust](clients/rust/README.ru.md) | Стабильный Rust, Cargo |
| [Bash](clients/bash/README.ru.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/ru/api.md) | Любой клиент HTTPS |

Для проверки папки с загрузками используйте `dir ПУТЬ`. Клиенты объединяют одинаковые хеши, проверяют до 100 за запрос и возвращают результат для каждого пути. [Пример для модератора](examples/README.ru.md) собирает очередь на проверку и оставляет файлы на месте.

## Как читать результат

| Код | Источник | Значение |
| --- | --- | --- |
| `0` | `not_found` | Запись не найдена. Это не гарантирует безопасность. |
| `1` | `service_listed` | Хеш есть в списке Xexle. |
| `2` | `validator_submitted` | Хеш добавил одобренный участник. |
| `3` | `user_reported` | Хеш прислал пользователь. Сообщение не проверено. |

Само совпадение не доказывает, что файл опасен или незаконен. Прежде чем принимать решение, изучите [источник и контекст](docs/ru/response-codes.md). **При ошибке результат неизвестен.** Никогда не заменяйте ошибку кодом `0`.

## Интеграция

- [Запросы к API](docs/ru/api.md) · [Лимиты](docs/ru/limits.md) · [Примеры](examples/README.ru.md) · [Инструкция для ИИ](ai/integration.ru.md)
- [Доступ валидатора](docs/ru/validators.md) · [Данные и конфиденциальность](docs/ru/privacy.md) · [Частые вопросы](docs/ru/faq.md) · [Поддержка](https://xexle.com/contact)
- [Участие в проекте и тесты](CONTRIBUTING.ru.md) · [Безопасность](SECURITY.ru.md) · [История изменений](CHANGELOG.ru.md)

© 2026 Xexle. [Лицензия MIT](LICENSE) распространяется на клиентский код и документацию. Для работы с сервисом действуют [условия использования](https://hashcheck.xexle.com/terms?lang=ru).
