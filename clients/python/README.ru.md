# Python

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужен Python 3.10 или новее. Дополнительные пакеты не требуются. Скопируйте [xexle_hashcheck.py](xexle_hashcheck.py) в приложение или запустите пример из текущего каталога.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
python3 xexle_hashcheck.py file README.md
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

Функция `hash_file(path)` вычисляет SHA-256 без отправки запроса. Метод `client.check_hashes([digest, ...])` возвращает словарь результатов по хешам, а `client.check_directory(path)` — по путям к файлам. У каждого результата есть поля `code` и `source`. Обрабатывайте исключения `LookupFailure`, `OSError`, `http.client.HTTPException` и `ValueError`. [Пример очереди проверки](../../examples/README.ru.md).
