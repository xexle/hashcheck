# JavaScript для Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Быстрый старт](../../docs/ru/quick-start.md)

Нужен Node.js 24.3 или новее. Установка пакетов не требуется. Для использования в приложении скопируйте [hashcheck.mjs](hashcheck.mjs) рядом со своим модулем.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). В режиме `hash` ключами служат хеши в нижнем регистре, в режимах `file` и `dir` — пути к файлам. При ошибке клиент выводит сообщение в stderr и завершает работу с ненулевым кодом.

Клиент отправляет только хеши SHA-256, до 100 разных значений за запрос. Между пакетами он ждёт 10 секунд. Выдерживайте [такую же паузу](../../docs/ru/limits.md) между вызовами с одного IP.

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

При обходе подпапок клиент проверяет обычные файлы и пропускает символические ссылки.
