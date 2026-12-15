# Bash

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужны Bash 3.2 или новее, OpenSSL, curl, jq 1.6 или новее и стандартные утилиты Unix. Команда `source ./hashcheck.sh` подключает функции к вашему скрипту.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

Функция `hashcheck_sha256` вычисляет SHA-256 локально. Для списка хешей используйте `hashcheck_hashes`, для папки — `hashcheck_dir`. Скрипт создаёт закрытую временную папку для путей, хешей и результатов и удаляет её при выходе.
