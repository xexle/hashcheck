# Go

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez Go 1.22 ou version ultérieure. La bibliothèque standard suffit.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Dans ce module, importez `xexle/hashcheck`. Dans un autre projet, copiez [hashcheck.go](hashcheck.go) dans un paquet et adaptez le chemin d’importation.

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

`client.CheckHashes([]string{...})` renvoie les codes indexés par empreinte en minuscules. `client.CheckDirectory(path)` renvoie les codes par chemin de fichier, répertoire indiqué compris. `hashcheck.HashFile(path)` calcule l’empreinte SHA-256 localement sans envoyer de requête.

Vérifiez toujours `err` avant de lire les résultats.
