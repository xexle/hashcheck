# JavaScript для Node.js

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужен Node.js 24.3 или новее. Установка пакетов не требуется. Для использования в приложении скопируйте [hashcheck.mjs](hashcheck.mjs) рядом со своим модулем.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```js
import { HashCheck, sources } from "./hashcheck.mjs";

const client = new HashCheck();
try {
  const code = await client.checkFile("./example.bin");
  console.log(code, sources[code]);
} catch (error) {
  console.error("Lookup incomplete", error.message);
}
```

Функция `hashFile(path)` вычисляет хеш локально. Метод `client.checkHashes([digest, ...])` возвращает коды по хешам, а `client.checkDirectory(path)` — по путям. Методы асинхронные. Обрабатывайте ошибки через `try/catch`.
