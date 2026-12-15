# Примеры интеграции

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Главная](../README.ru.md)

## Очередь для модератора

Из корня проекта выполните команду, заменив `./uploads` путём к папке, которую вправе проверять.

```sh
python3 examples/review.py ./uploads
```

[Скрипт](review.py) использует [клиент Python](../clients/python/README.ru.md) и выводит отдельную строку JSON для каждого совпадения. Пример с вымышленными данными выглядит так.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

Файлы остаются без изменений. Модератор может изучить источник до принятия решения. Код завершения ноль при пустом выводе означает, что среди проверенных файлов совпадений нет или каталог пуст. Ненулевой код означает незавершённую проверку. Ограничьте доступ к отчёту, поскольку он содержит локальные пути.

## Два хеша за один вызов

Запустите из `clients/python`. Пример создаёт две строки на устройстве и отправляет в API только их хеши.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Оба примера используют публичный сервис. Между запросами с одного IP выдерживайте десять секунд. Для работы без обращения к сервису подходят [локальные тесты](../CONTRIBUTING.ru.md).
