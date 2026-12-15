<?php

declare(strict_types=1);

use Xexle\HashCheck;

require_once __DIR__ . '/HashCheck.php';

try {
    $port = getenv('HASHCHECK_TEST_PORT');
    $client = new HashCheck($port === false ? null : $port);
    $mode = $argv[1] ?? '';
    $args = array_slice($argv, 2);
    $result = match (true) {
        $mode === 'hash' && count($args) > 0 => $client->checkHashes($args),
        $mode === 'file' && count($args) === 1 => [$args[0] => $client->checkFile($args[0])],
        $mode === 'dir' && count($args) === 1 => $client->checkDirectory($args[0]),
        default => throw new InvalidArgumentException('Expected hash HEX [HEX ...] | file PATH | dir PATH'),
    };
    echo json_encode((object) $result, JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES), PHP_EOL;
} catch (Throwable $error) {
    fwrite(STDERR, $error->getMessage() . PHP_EOL);
    exit(1);
}
