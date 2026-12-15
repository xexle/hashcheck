<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

**Vérifiez si Xexle possède une entrée pour un fichier sans envoyer le fichier.** Les clients calculent l’empreinte SHA-256 sur votre appareil et transmettent uniquement cette empreinte. La consultation publique est gratuite et ne nécessite aucune clé d’API.

[Démarrage rapide](docs/fr/quick-start.md) · [Référence de l’API](docs/fr/api.md) · [OpenAPI](openapi/openapi.yaml) · [Vérification en ligne](https://hashcheck.xexle.com/?lang=fr)

## Première vérification

À la racine du projet, exécutez la commande suivante pour vérifier un fichier local. Python 3.10 ou une version ultérieure suffit, sans paquet supplémentaire.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Par exemple, `{"README.md": 0}` indique que la recherche a abouti et qu’aucune entrée ne correspond à l’empreinte. Le résultat peut changer. Respectez un intervalle d’au moins **10 secondes entre deux requêtes** depuis la même adresse IP, y compris via le formulaire en ligne.

## Choisir un client

Chaque dossier contient une bibliothèque et un exemple en ligne de commande. Choisissez un langage pour consulter les prérequis et un exemple d’intégration.

| Client | Prérequis | Client | Prérequis |
| --- | --- | --- | --- |
| [Python](clients/python/README.fr.md) | Python 3.10+ | [Go](clients/go/README.fr.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.fr.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.fr.md) | Node.js 24.3+ |
| [PHP](clients/php/README.fr.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.fr.md) | .NET 10 |
| [Java](clients/java/README.fr.md) | JDK 17+, Gson | [Rust](clients/rust/README.fr.md) | Version stable de Rust et Cargo |
| [Bash](clients/bash/README.fr.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/fr/api.md) | Tout client HTTPS |

Utilisez `dir CHEMIN` pour vérifier un dossier de fichiers reçus. Les clients regroupent les empreintes distinctes par lots de 100 au maximum, puis associent chaque résultat aux chemins locaux correspondants. Vous pouvez [créer une file de vérification](examples/README.fr.md) sans déplacer ni supprimer les fichiers.

## Interpréter le résultat

| Code | Source | Signification |
| --- | --- | --- |
| `0` | `not_found` | Aucune entrée trouvée. Cela ne garantit pas que le fichier soit sûr. |
| `1` | `service_listed` | L’empreinte figure dans la liste de Xexle. |
| `2` | `validator_submitted` | Un validateur agréé a transmis l’entrée. |
| `3` | `user_reported` | Un utilisateur a signalé le fichier. Le signalement reste à vérifier. |

Une correspondance seule ne prouve pas qu’un fichier est dangereux ou illégal. Examinez [la source et le contexte](docs/fr/response-codes.md) avant toute décision. **En cas d’erreur, le résultat reste inconnu.** N’attribuez jamais le code `0` à une requête qui a échoué.

## Intégration

- [API de consultation](docs/fr/api.md) · [Limites des requêtes](docs/fr/limits.md) · [Exemples](examples/README.fr.md) · [Guide pour les assistants IA](ai/integration.fr.md)
- [Accès des validateurs](docs/fr/validators.md) · [Confidentialité](docs/fr/privacy.md) · [Questions fréquentes](docs/fr/faq.md) · [Assistance](https://xexle.com/contact)
- [Contributions et tests locaux](CONTRIBUTING.fr.md) · [Sécurité](SECURITY.fr.md) · [Journal des modifications](CHANGELOG.fr.md)

© 2026 Xexle. La [licence MIT](LICENSE) couvre les clients et leur documentation. Le service en ligne est régi par ses propres [conditions d’utilisation](https://hashcheck.xexle.com/terms?lang=fr).
