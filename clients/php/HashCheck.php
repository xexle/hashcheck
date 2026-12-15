<?php

declare(strict_types=1);

namespace Xexle;

use DirectoryIterator;
use InvalidArgumentException;
use RuntimeException;

final class HashCheck
{
    public const SOURCES = ['not_found', 'service_listed', 'validator_submitted', 'user_reported'];

    private string $url = 'https://hashcheck.xexle.com/api/check';

    public function __construct(?string $testPort = null)
    {
        if ($testPort !== null) {
            if (!preg_match('/\A[1-9][0-9]{0,4}\z/', $testPort) || (int) $testPort > 65535) {
                throw new InvalidArgumentException('Invalid test port');
            }
            $this->url = "http://127.0.0.1:$testPort/api/check";
        }
    }

    public static function hashFile(string $path): string
    {
        if (preg_match('~\A[a-z][a-z0-9+.-]*://~i', $path) || is_link($path) || !is_file($path)) {
            throw new InvalidArgumentException('Expected a regular local file');
        }
        $hash = hash_file('sha256', $path);
        if ($hash === false) {
            throw new RuntimeException('Could not hash the file');
        }
        return $hash;
    }

    /** @return array<string, int> Codes keyed by normalized SHA-256 digest. */
    public function checkHashes(array $hashes): array
    {
        if (!$hashes) {
            throw new InvalidArgumentException('Expected at least one hash');
        }
        $unique = [];
        foreach ($hashes as $hash) {
            if (!is_string($hash) || !preg_match('/\A[0-9A-Fa-f]{64}\z/', $hash)) {
                throw new InvalidArgumentException('Expected a hexadecimal SHA-256 digest');
            }
            $unique[strtolower($hash)] = true;
        }

        $result = [];
        foreach (array_chunk(array_keys($unique), 100) as $index => $batch) {
            if ($index > 0) {
                sleep(10);
            }
            $result += $this->lookup($batch);
        }
        return $result;
    }

    private function lookup(array $batch): array
    {
        $request = curl_init($this->url);
        curl_setopt_array($request, [
            CURLOPT_POSTFIELDS => http_build_query([
                'hashes' => implode(',', $batch),
                'include_missing' => '1',
            ]),
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => 30,
            CURLOPT_FOLLOWLOCATION => false,
        ]);
        $body = curl_exec($request);
        if ($body === false) {
            throw new RuntimeException(curl_error($request));
        }
        $status = curl_getinfo($request, CURLINFO_RESPONSE_CODE);
        if ($status < 200 || $status >= 300) {
            throw new RuntimeException("HashCheck HTTP $status");
        }
        $reply = json_decode($body, false, 32, JSON_THROW_ON_ERROR);
        if (($reply->status ?? null) !== true ||
            (property_exists($reply, 'message') && $reply->message !== '')) {
            $message = $reply->message ?? null;
            throw new RuntimeException(is_string($message) && $message !== '' ? $message : 'HashCheck lookup failed');
        }

        $result = [];
        foreach ($batch as $hash) {
            $code = $reply->data->{$hash} ?? null;
            if (!is_int($code) || !isset(self::SOURCES[$code])) {
                throw new RuntimeException('Missing or invalid HashCheck result');
            }
            $result[$hash] = $code;
        }
        return $result;
    }

    public function checkFile(string $path): int
    {
        $hash = self::hashFile($path);
        return $this->checkHashes([$hash])[$hash];
    }

    /** @return array<string, int> Codes keyed by file path. */
    public function checkDirectory(string $directory): array
    {
        if (preg_match('~\A[a-z][a-z0-9+.-]*://~i', $directory) || is_link($directory) || !is_dir($directory)) {
            throw new InvalidArgumentException('Expected a local directory');
        }
        $files = [];
        foreach (self::filesUnder($directory) as $path) {
            $files[$path] = self::hashFile($path);
        }
        if (!$files) {
            return [];
        }
        $codes = $this->checkHashes(array_values($files));
        return array_map(static fn(string $hash): int => $codes[$hash], $files);
    }

    private static function filesUnder(string $directory): iterable
    {
        foreach (new DirectoryIterator($directory) as $entry) {
            if ($entry->isDot() || $entry->isLink()) {
                continue;
            }
            if ($entry->isDir()) {
                yield from self::filesUnder($entry->getPathname());
            } elseif ($entry->isFile()) {
                yield $entry->getPathname();
            }
        }
    }
}
