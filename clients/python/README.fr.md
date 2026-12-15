# Python

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez Python 3.10 ou version ultérieure. Aucune dépendance externe n’est requise.

## Exécution depuis ce répertoire

```sh
python3 xexle_hashcheck.py file README.md
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Exécutez l’exemple depuis ce répertoire ou copiez [xexle_hashcheck.py](xexle_hashcheck.py) dans votre application.

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)` calcule l’empreinte SHA-256 hors ligne et la renvoie en minuscules. `client.check_hashes([digest, ...])` associe chaque empreinte en minuscules à son résultat. `client.check_directory(path)` associe chaque chemin de fichier à son résultat, même en cas de doublons. Chaque résultat contient `code` et `source`.

En cas d’échec, le résultat est **indéterminé**. Interceptez `LookupFailure`, `OSError`, `http.client.HTTPException` et `ValueError` au point d’appel du client dans votre application. Consultez l’[exemple de file d’attente de vérification](../../examples/README.fr.md) et son [code source](../../examples/review.py).
