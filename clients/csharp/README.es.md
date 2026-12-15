# C# / .NET

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa el SDK de .NET 10. Compila con `dotnet build -c Release` en este directorio. En macOS y Linux, el cliente usa la utilidad del sistema `test` para distinguir los archivos vacíos de las tuberías con nombre.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

En el otro proyecto de .NET 10, agrega una referencia al proyecto [HashCheck.csproj](HashCheck.csproj).

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` devuelve códigos indexados por hash en minúsculas. `CheckDirectoryAsync(string)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `HashCheck.HashFileAsync(string)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

Todos los métodos asíncronos aceptan un token de cancelación. Si se produce una excepción, considera que la consulta ha fallado.
