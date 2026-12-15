# C# и .NET

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Быстрый старт](../../docs/ru/quick-start.md)

Нужен SDK .NET 10. Выполните `dotnet build -c Release` в текущей папке. На macOS и Linux клиент использует системную утилиту `test`, чтобы отличить пустой файл от именованного канала.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). В режиме `hash` ключами служат хеши в нижнем регистре, в режимах `file` и `dir` — пути к файлам. При ошибке клиент выводит сообщение в stderr и завершает работу с ненулевым кодом.

Клиент отправляет только хеши SHA-256, до 100 разных значений за запрос. Между пакетами он ждёт 10 секунд. Выдерживайте [такую же паузу](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

Для интеграции добавьте ссылку на проект [HashCheck.csproj](HashCheck.csproj). Метод `HashCheck.HashFileAsync` вычисляет хеш локально. Методы `CheckHashesAsync` и `CheckDirectoryAsync` возвращают коды по хешам и путям. Асинхронные методы принимают токен отмены. При исключении считайте проверку неудавшейся.
