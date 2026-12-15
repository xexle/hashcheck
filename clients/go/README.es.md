# Go

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa Go 1.22 o posterior. El cliente solo necesita la biblioteca estándar.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Para desarrollar en este módulo, importa `xexle/hashcheck`. En otro proyecto, copia [hashcheck.go](hashcheck.go) en un paquete y ajusta la ruta de importación.

```go
package main

import (
    "fmt"
    "log"
    "xexle/hashcheck"
)

func main() {
    client := hashcheck.Client{}
    code, err := client.CheckFile("example.bin")
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(code, code.Source())
}
```

`client.CheckHashes([]string{...})` devuelve códigos indexados por hash en minúsculas. `client.CheckDirectory(path)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `hashcheck.HashFile(path)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

Comprueba siempre `err` antes de leer los resultados.
