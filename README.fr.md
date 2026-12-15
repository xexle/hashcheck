<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — API de vérification des empreintes SHA-256 pour la modération de contenu

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

**Xexle HashCheck est une API gratuite qui permet de vérifier si l’empreinte SHA-256 d’un fichier figure dans la base de données de Xexle.** Les neuf clients calculent les empreintes localement. Les fichiers, leurs noms et leurs chemins restent sur votre appareil. Les consultations publiques ne nécessitent aucune clé d’API.

Vous pouvez vérifier un fichier, un dossier ou jusqu’à **100 empreintes SHA-256 par requête**. Pour chaque correspondance, HashCheck indique la source de l’entrée. Les modérateurs peuvent ainsi décider quels fichiers envoyés sur la plateforme méritent un examen.

[Démarrage rapide](docs/fr/quick-start.md) · [Référence de l’API](docs/fr/api.md) · [OpenAPI](openapi/openapi.yaml) · [Vérification en ligne](https://hashcheck.xexle.com/?lang=fr)

## Première vérification

À la racine du dépôt, exécutez cette commande avec Python 3.10 ou une version ultérieure. Elle transmet l’empreinte du fichier README.md à l’API publique. Aucun paquet supplémentaire n’est nécessaire.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Par exemple, `{"README.md": 0}` indique que la recherche a abouti et qu’aucune entrée ne correspond à l’empreinte. Le résultat peut changer. Respectez un intervalle d’au moins **10 secondes entre deux requêtes** depuis la même adresse IP, y compris via le formulaire en ligne.

## Choisir un client

Chaque dossier contient une bibliothèque et un exemple en ligne de commande. Le [guide de démarrage rapide](docs/fr/quick-start.md) montre comment vérifier le même fichier dans les neuf langages.

| Client | Prérequis | Client | Prérequis |
| --- | --- | --- | --- |
| [Python](clients/python/README.fr.md) | Python 3.10+ | [Go](clients/go/README.fr.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.fr.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.fr.md) | Node.js 24.3+ |
| [PHP](clients/php/README.fr.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.fr.md) | .NET 10 |
| [Java](clients/java/README.fr.md) | JDK 17+, Gson | [Rust](clients/rust/README.fr.md) | Version stable de Rust et Cargo |
| [Bash](clients/bash/README.fr.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/fr/api.md) | Tout client HTTPS |

## Comment les plateformes peuvent-elles utiliser HashCheck ?

- **Réseaux sociaux.** Vérifiez une image avant de la redimensionner pour une publication. Si son empreinte correspond à un signalement d’utilisateur, [ajoutez l’image à la file de vérification](examples/README.fr.md) en précisant la source du signalement.
- **Services d’hébergement de fichiers.** Utilisez `dir PATH` pour vérifier un dossier de fichiers reçus. À chaque exécution, les clients vérifient chaque empreinte distincte une seule fois et associent le résultat à tous les chemins locaux correspondants. Pour 250 fichiers ayant 80 empreintes distinctes, une seule requête suffit.
- **Applications de messagerie.** Lorsqu’un utilisateur signale une pièce jointe, vérifiez son empreinte sur un appareil qui a déjà accès au fichier. Le modérateur peut comparer le résultat au signalement sans transmettre la pièce jointe à HashCheck.

## Interpréter le résultat

L’[API de consultation](docs/fr/api.md) renvoie un code d’origine pour chaque correspondance. Si plusieurs sources contiennent la même empreinte, l’API renvoie un seul code selon l’ordre de priorité `1` → `2` → `3`. Ces codes indiquent qui a fourni l’entrée. Ils ne mesurent pas le risque.

| Code | Source | Signification |
| --- | --- | --- |
| `0` | `not_found` | Aucune entrée trouvée. Cela ne garantit pas que le fichier soit sûr. |
| `1` | `service_listed` | L’empreinte figure dans la liste de Xexle. |
| `2` | `validator_submitted` | Un validateur agréé a transmis l’entrée. |
| `3` | `user_reported` | Un utilisateur a signalé le fichier. Le signalement reste à vérifier. |

Une correspondance seule ne prouve pas qu’un fichier est dangereux ou illégal. Examinez [la source et le contexte](docs/fr/response-codes.md) avant toute décision. **En cas d’erreur, le résultat reste inconnu.** N’attribuez jamais le code `0` à une requête qui a échoué.

## Questions fréquentes

### HashCheck peut-il retrouver un fichier renommé ou modifié ?

Renommer un fichier ne change pas son empreinte SHA-256. Recompresser une image ou modifier ses métadonnées peut changer les octets du fichier et donc son empreinte. HashCheck recherche uniquement les correspondances exactes et ne peut pas repérer les images visuellement similaires.

### Quelles données l’API reçoit-elle ?

Les clients transmettent les empreintes SHA-256 et une option de consultation via HTTPS. Le service peut voir l’adresse IP utilisée pour la connexion. Des fichiers identiques ont la même empreinte. Découvrez [quelles données quittent votre appareil](docs/fr/privacy.md).

### Pourquoi l’API a-t-elle renvoyé un objet `data` vide ?

Si la requête aboutit sans trouver de correspondance, l’objet `data` est vide. Par défaut, `/api/check` renvoie uniquement les correspondances. Vérifiez d’abord que `status` vaut `true` et qu’il n’y a ni message d’erreur ni demande d’attente. Pour obtenir un résultat explicite pour chaque empreinte acceptée, envoyez `include_missing=1`. Consultez l’[exemple de requête et de réponse](docs/fr/api.md).

### HashCheck peut-il remplacer un outil de détection des logiciels malveillants ?

Non. HashCheck recherche les entrées existantes à partir de l’empreinte. Le service n’analyse ni le contenu ni le comportement du fichier. Continuez à rechercher les logiciels malveillants et à effectuer vos contrôles de modération.

## Ressources pour l’intégration

Sur le [site officiel de HashCheck](https://hashcheck.xexle.com/?lang=fr), consultez la [documentation de l’API](https://hashcheck.xexle.com/api?lang=fr), les [exemples de code](https://hashcheck.xexle.com/libraries?lang=fr) et la [FAQ du service](https://hashcheck.xexle.com/faq?lang=fr).

- [API de consultation](docs/fr/api.md) · [Limites des requêtes](docs/fr/limits.md) · [Exemples](examples/README.fr.md) · [Guide pour les assistants IA](ai/integration.fr.md)
- [Accès des validateurs](docs/fr/validators.md) · [Confidentialité](docs/fr/privacy.md) · [Questions fréquentes](docs/fr/faq.md) · [Assistance](https://xexle.com/contact)
- [Contributions et tests locaux](CONTRIBUTING.fr.md) · [Sécurité](SECURITY.fr.md) · [Journal des modifications](CHANGELOG.fr.md)

© 2026 Xexle. La [licence MIT](LICENSE) couvre les clients et leur documentation. Le service en ligne est régi par ses propres [conditions d’utilisation](https://hashcheck.xexle.com/terms?lang=fr).
