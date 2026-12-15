# Rust

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez la version stable de Rust et Cargo. Lors de la première compilation, Cargo télécharge les dépendances depuis crates.io.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Dans le fichier Cargo.toml de l’autre projet local, ajoutez `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` sous `[dependencies]`. Adaptez le chemin relatif à votre copie du dépôt.

```rust
use std::path::Path;
use xexle_hashcheck::{source, Client, Result};

fn main() -> Result<()> {
    let client = Client::default();
    let code = client.check_file(Path::new("example.bin"))?;
    println!("{code} {}", source(code));
    Ok(())
}
```

`client.check_hashes(&[...])` renvoie les codes indexés par empreinte en minuscules. `client.check_directory(path)` renvoie les codes par chemin de fichier, répertoire indiqué compris. `hash_file(path)` calcule l’empreinte SHA-256 localement sans envoyer de requête.

Ces opérations sont synchrones. Les chemins servant de clés sont encodés en UTF-8. Traitez les erreurs avec `Result`.
