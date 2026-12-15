# Java

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужен JDK 17 или новее. На macOS или Linux выполните `sh build.sh`. Скрипт скачает Gson 2.13.2 из Maven Central, проверит SHA-256 с помощью shasum и скомпилирует клиент.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

```java
import com.xexle.hashcheck.HashCheck;
import java.nio.file.Path;

class Example {
    public static void main(String[] args) throws Exception {
        var client = new HashCheck();
        int code = client.checkFile(Path.of("example.bin"));
        System.out.println(HashCheck.source(code));
    }
}
```

Для интеграции скопируйте [HashCheck.java](HashCheck.java) в пакет `com.xexle.hashcheck` и добавьте зависимость `com.google.code.gson:gson:2.13.2`. Метод `HashCheck.hashFile` вычисляет хеш локально. Методы `checkHashes` и `checkDirectory` возвращают коды по хешам и путям соответственно.
