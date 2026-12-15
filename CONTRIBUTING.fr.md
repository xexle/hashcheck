# Contribuer

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [Español](CONTRIBUTING.es.md) · [Português](CONTRIBUTING.pt-BR.md) · [Deutsch](CONTRIBUTING.de.md) · **Français** · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

Utilisez des données synthétiques. Joignez un test reproductible à toute modification du traitement des requêtes ou des réponses. Conservez les commandes communes, les codes de source et la distinction entre un échec de la requête et l’absence de résultat. Mettez à jour les huit versions linguistiques ensemble.

## Tests locaux

Sous macOS ou Linux, exécutez les commandes à la racine du projet avec Python 3.10 ou une version ultérieure et les [outils nécessaires à vos clients](README.fr.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Passez à `tests/run.sh` un ou plusieurs noms de la liste `python javascript typescript php bash go java rust csharp`. Sans argument, le script teste les neuf clients. Les tests utilisent un dossier temporaire et un serveur HTTP local. Chaque client attend réellement dix secondes entre les lots. Le script définit `HASHCHECK_TEST_PORT` uniquement pour les processus enfants. Laissez cette variable non définie en utilisation normale.

Les tests ne contactent pas Xexle. La compilation peut télécharger des outils et des dépendances. Pour valider le schéma, installez `openapi-spec-validator==0.9.0` dans un environnement virtuel et exécutez `openapi-spec-validator openapi/openapi.yaml`.

Utilisez le [canal privé](SECURITY.fr.md) pour signaler un problème de sécurité. Ne publiez aucun fichier réel, aucune empreinte privée, aucune donnée personnelle et aucun identifiant confidentiel.
