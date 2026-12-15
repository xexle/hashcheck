# Exemples d’intégration

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Accueil](../README.fr.md)

## Examiner les fichiers reçus

À la racine du dépôt, exécutez la commande suivante en remplaçant `./uploads` par un répertoire local que vous avez l’autorisation de vérifier.

```sh
python3 examples/review.py ./uploads
```

Le script [review.py](review.py) utilise le [client Python](../clients/python/README.fr.md) et produit une ligne JSON par correspondance. Les noms de fichiers et les résultats de cet exemple sont fictifs.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

Le script laisse les fichiers intacts. L’équipe de modération peut examiner la source avant de prendre une décision. Un code de sortie nul sans aucune sortie indique que les fichiers vérifiés n’ont donné aucune correspondance ou que le répertoire est vide. Un code non nul signale une vérification incomplète. Protégez la sortie, car elle contient des chemins locaux.

## Vérifier deux empreintes en une seule opération

Exécutez le code depuis `clients/python`. Les deux chaînes de test sont créées localement. Seules leurs empreintes sont envoyées à l’API.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Les deux exemples utilisent le service public. Attendez au moins 10 secondes entre les requêtes depuis une même adresse IP. Pour travailler hors ligne, consultez les [tests locaux](../CONTRIBUTING.fr.md).
