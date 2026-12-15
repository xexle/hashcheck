# Démarrage rapide

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · [Español](../es/quick-start.md) · [Português](../pt-BR/quick-start.md) · [Deutsch](../de/quick-start.md) · **Français** · [Русский](../ru/quick-start.md) · [한국어](../ko/quick-start.md)

[Accueil](../../README.fr.md)

## Vérifier un fichier

Ouvrez le dossier du projet et choisissez **une seule commande**. Tous les exemples vérifient le même fichier README local et envoient une requête réelle à HashCheck. Pour essayer les clients sans transmettre d’empreintes au service, lancez les [tests locaux](../../CONTRIBUTING.fr.md).

| Langage | Commande à exécuter à la racine du dépôt |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

Ces commandes sont prévues pour macOS et Linux. Java et Rust peuvent télécharger des dépendances lors de la première compilation. TypeScript utilise le module du répertoire JavaScript voisin. Consultez les [prérequis](../../README.fr.md).

## Changer les données à vérifier

Remplacez `file README.md` à la fin de la commande par l’une des options suivantes.

- `hash DIGEST [DIGEST ...]` vérifie des empreintes SHA-256 de 64 caractères hexadécimaux. Les clés du résultat sont les empreintes en minuscules.
- `file "my file.bin"` vérifie un fichier ordinaire. La clé du résultat est le chemin local.
- `dir ./uploads` vérifie les fichiers ordinaires du répertoire et de ses sous-répertoires en ignorant les liens symboliques. Si le répertoire est vide, la commande renvoie `{}` sans envoyer de requête.

En cas de succès, la commande affiche un objet JSON contenant les [codes de résultat](response-codes.md). En cas d’échec, elle écrit un diagnostic sur stderr et se termine avec un code de sortie non nul. Vérifiez ce code avant de lire la sortie. Respectez la [limite partagée par adresse IP](limits.md), même si vous utilisez plusieurs programmes.

Pour envoyer directement une requête HTTP, consultez l’[exemple avec curl](api.md). Pour utiliser une bibliothèque, consultez les [exemples d’intégration](../../examples/README.fr.md).
