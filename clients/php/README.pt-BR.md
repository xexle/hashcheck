# HashCheck para PHP

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use PHP 8.1 ou superior com a extensão cURL. Não é necessário instalar pacotes do Composer.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

Copie [HashCheck.php](HashCheck.php) para o mesmo diretório do seu script.

```php
<?php

use Xexle\HashCheck;

require_once __DIR__ . '/HashCheck.php';

$client = new HashCheck();
try {
    $code = $client->checkFile(__DIR__ . '/example.bin');
    echo $code, ' ', HashCheck::SOURCES[$code], PHP_EOL;
} catch (Throwable $error) {
    error_log('HashCheck lookup incomplete');
}
```

`$client->checkHashes([$digest, ...])` retorna códigos indexados por hash em minúsculas. `$client->checkDirectory($path)` retorna códigos por caminho de arquivo, incluindo o diretório informado. `HashCheck::hashFile($path)` calcula o SHA-256 localmente sem enviar uma solicitação.

As consultas em lote retornam um array associativo. A verificação recursiva examina arquivos comuns e ignora links simbólicos. Execute tarefas grandes em segundo plano, fora da requisição web. Confira o [significado dos códigos](../../docs/pt-BR/response-codes.md) antes de agir sobre uma correspondência.
