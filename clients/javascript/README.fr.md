# HashCheck pour Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez Node.js 24.3 ou version ultérieure. Le client utilise les modules intégrés et ne nécessite aucun paquet npm.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Copiez [hashcheck.mjs](hashcheck.mjs) dans le répertoire du module de votre application.

```js
import { HashCheck, sources } from "./hashcheck.mjs";

const client = new HashCheck();
try {
  const code = await client.checkFile("./example.bin");
  console.log(code, sources[code]);
} catch (error) {
  console.error("Lookup incomplete", error.message);
}
```

`client.checkHashes([digest, ...])` renvoie les codes indexés par empreinte en minuscules. `client.checkDirectory(path)` renvoie les codes par chemin de fichier, répertoire indiqué compris. `hashFile(path)` calcule l’empreinte SHA-256 localement sans envoyer de requête.

La fonction `hashFile` est exportée séparément. La vérification parcourt les sous-répertoires et ignore les liens symboliques. Gérez les erreurs des appels asynchrones avec `try/catch`. Consultez la [signification des codes](../../docs/fr/response-codes.md) avant de prendre une décision de modération à partir d’une correspondance.
