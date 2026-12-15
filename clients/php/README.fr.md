# HashCheck pour PHP

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez PHP 8.1 ou version ultérieure avec l’extension cURL. Aucun paquet Composer n’est nécessaire.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Copiez [HashCheck.php](HashCheck.php) dans le répertoire de votre script.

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

`$client->checkHashes([$digest, ...])` renvoie les codes indexés par empreinte en minuscules. `$client->checkDirectory($path)` renvoie les codes par chemin de fichier, répertoire indiqué compris. `HashCheck::hashFile($path)` calcule l’empreinte SHA-256 localement sans envoyer de requête.

Les requêtes par lots renvoient un tableau associatif. La vérification parcourt récursivement les fichiers ordinaires et ignore les liens symboliques. Exécutez les tâches longues en arrière-plan, en dehors de la requête web. Consultez la [signification des codes](../../docs/fr/response-codes.md) avant d’agir sur une correspondance.
