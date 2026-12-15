# TypeScript для Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md)

[Быстрый старт](../../docs/ru/quick-start.md)

Нужен Node.js 24.3 или новее с поддержкой TypeScript. Оставьте рядом каталог [javascript](../javascript/README.ru.md). Оба клиента используют общие функции проверки входных данных, работы с файлами и сетью. Сборка и дополнительные пакеты не требуются.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). В режиме `hash` ключами служат хеши в нижнем регистре, в режимах `file` и `dir` — пути к файлам. При ошибке клиент выводит сообщение в stderr и завершает работу с ненулевым кодом.

Клиент отправляет только хеши SHA-256, до 100 разных значений за запрос. Между пакетами он ждёт 10 секунд. Выдерживайте [такую же паузу](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

Сохраните пример рядом с [hashcheck.mts](hashcheck.mts). Метод `inspectFile` возвращает путь, типизированный код и [название источника](../../docs/ru/response-codes.md). Для числового кода используйте `checkFile`. Для списков хешей и рекурсивной проверки папок доступны `checkHashes` и `checkDirectory`. При ошибке промис отклоняется.

Необязательная проверка типов с установленным TypeScript 5.9 или новее

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
