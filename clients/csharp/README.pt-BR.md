# C# / .NET

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use o SDK do .NET 10 e execute `dotnet build -c Release` neste diretório. No macOS e no Linux, o cliente usa o utilitário `test` do sistema para distinguir arquivos vazios de pipes nomeados.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

No outro projeto .NET 10, adicione uma referência ao projeto [HashCheck.csproj](HashCheck.csproj).

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` retorna códigos indexados por hash em minúsculas. `CheckDirectoryAsync(string)` retorna códigos por caminho de arquivo, incluindo o diretório informado. `HashCheck.HashFileAsync(string)` calcula o SHA-256 localmente sem enviar uma solicitação.

Todos os métodos assíncronos aceitam um token de cancelamento. Uma exceção indica que a consulta falhou.
