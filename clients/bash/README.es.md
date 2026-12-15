# Bash

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Necesitas Bash 3.2 o posterior, OpenSSL, curl, jq 1.6 o posterior y las utilidades estándar de Unix.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Carga el script con `source` para reutilizar sus funciones. Un código de salida distinto de cero indica que la consulta ha fallado.

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

Usa `hashcheck_sha256 PATH` para calcular un hash localmente, `hashcheck_hashes HASH [HASH ...]` para consultar varios hashes y `hashcheck_dir PATH` para recorrer un directorio de forma recursiva. El cliente guarda las rutas, los hashes y los resultados en un directorio temporal privado que elimina al salir.
