# Python

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Быстрый старт](../../docs/ru/quick-start.md)

Нужен Python 3.10 или новее. Дополнительные пакеты не требуются. Скопируйте [xexle_hashcheck.py](xexle_hashcheck.py) в приложение или запустите пример из текущего каталога.

## Запуск из этой папки

Проверьте файл README.md или укажите путь к другому файлу.

```sh
python3 xexle_hashcheck.py file README.md
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). В режиме `hash` ключами служат хеши в нижнем регистре, в режимах `file` и `dir` — пути к файлам. При ошибке клиент выводит сообщение в stderr и завершает работу с ненулевым кодом.

Клиент отправляет только хеши SHA-256, до 100 разных значений за запрос. Между пакетами он ждёт 10 секунд. Выдерживайте [такую же паузу](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

Функция `hash_file(path)` вычисляет SHA-256 без отправки запроса. Метод `client.check_hashes([digest, ...])` возвращает словарь результатов по хешам, а `client.check_directory(path)` — по путям к файлам. Для одинаковых файлов сохраняются все пути. У каждого результата есть поля `code` и `source`. При сбое результат **не определён**. Обрабатывайте исключения `LookupFailure`, `OSError`, `http.client.HTTPException` и `ValueError`. См. [пример очереди проверки](../../examples/README.ru.md) и его [исходный код](../../examples/review.py).
