# Java

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use o JDK 17 ou superior. No macOS ou Linux, execute `sh build.sh` neste diretório. O script usa curl para baixar o Gson 2.13.2 do Maven Central, confere o SHA-256 com shasum e compila o cliente.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

Em outro projeto, copie [HashCheck.java](HashCheck.java) para o pacote `com.xexle.hashcheck` e adicione a dependência `com.google.code.gson:gson:2.13.2`.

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

`checkHashes(Collection<String>)` retorna códigos indexados por hash em minúsculas. `checkDirectory(Path)` retorna códigos por caminho de arquivo, incluindo o diretório informado. `HashCheck.hashFile(Path)` calcula o SHA-256 localmente sem enviar uma solicitação.

Uma exceção indica falha na consulta.
