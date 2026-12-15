# Java

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa JDK 17 o posterior. En macOS o Linux, ejecuta `sh build.sh` en este directorio. El script descarga Gson 2.13.2 de Maven Central con curl, verifica su SHA-256 con shasum y compila el cliente.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

En otro proyecto, copia [HashCheck.java](HashCheck.java) en el paquete `com.xexle.hashcheck` y añade la dependencia `com.google.code.gson:gson:2.13.2`.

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

`checkHashes(Collection<String>)` devuelve códigos indexados por hash en minúsculas. `checkDirectory(Path)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `HashCheck.hashFile(Path)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

Si se produce una excepción, considera que la consulta ha fallado.
