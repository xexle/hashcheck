# Go

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Быстрый старт](../../docs/ru/quick-start.md)

Нужен Go 1.22 или новее. Используется только стандартная библиотека. Из этого модуля импортируйте `xexle/hashcheck`. В другом проекте скопируйте [hashcheck.go](hashcheck.go) в отдельный пакет и скорректируйте путь импорта.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). В режиме `hash` ключами служат хеши в нижнем регистре, в режимах `file` и `dir` — пути к файлам. При ошибке клиент выводит сообщение в stderr и завершает работу с ненулевым кодом.

Клиент отправляет только хеши SHA-256, до 100 разных значений за запрос. Между пакетами он ждёт 10 секунд. Выдерживайте [такую же паузу](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```go
package main

import (
    "fmt"
    "log"
    "xexle/hashcheck"
)

func main() {
    client := hashcheck.Client{}
    code, err := client.CheckFile("example.bin")
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(code, code.Source())
}
```

Функция `hashcheck.HashFile(path)` вычисляет SHA-256 локально. Метод `client.CheckHashes` возвращает коды по хешам, а `client.CheckDirectory` — по путям. Проверяйте `err` перед чтением кода.
