# Java

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use JDK 17 or newer. On macOS or Linux, run `sh build.sh` from this directory. It uses curl to fetch Gson 2.13.2 from Maven Central, verifies its SHA-256 with shasum, and compiles the client. Choose one example.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

To use the client in another project, copy `HashCheck.java` into the `com.xexle.hashcheck` package and add `com.google.code.gson:gson:2.13.2` as a dependency.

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

`checkHashes(Collection<String>)` returns codes keyed by lowercase hash. `checkDirectory(Path)` returns codes keyed by file path, including the directory. `HashCheck.hashFile(Path)` only computes the local hash.

Each call pauses ten seconds between batches. Space separate calls at least ten seconds apart on the same IP. Treat exceptions as failed checks.
