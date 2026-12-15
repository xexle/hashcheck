# C# и .NET

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужен SDK .NET 10. Выполните `dotnet build -c Release` в текущей папке. На macOS и Linux клиент использует системную утилиту `test`, чтобы отличить пустой файл от именованного канала.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

Для интеграции добавьте ссылку на проект [HashCheck.csproj](HashCheck.csproj). Метод `HashCheck.HashFileAsync` вычисляет хеш локально. Методы `CheckHashesAsync` и `CheckDirectoryAsync` возвращают коды по хешам и путям. Асинхронные методы принимают токен отмены.
