# HashCheck pour TypeScript

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez Node.js 24.3 ou version ultérieure avec prise en charge native de TypeScript. Placez ce répertoire à côté de [javascript](../javascript/README.fr.md) pour que les deux clients partagent le transport réseau, la validation et le traitement des fichiers. Aucune compilation ni installation de paquets n’est requise pour l’exécution.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Enregistrez votre module dans le même répertoire que [hashcheck.mts](hashcheck.mts).

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` renvoie le chemin local, un code typé et un [libellé de source](../../docs/fr/response-codes.md). Si la requête échoue, la promesse est rejetée. Utilisez `checkFile` pour obtenir uniquement le code numérique. Les [méthodes Node.js communes](../javascript/README.fr.md) `checkHashes` et `checkDirectory` permettent respectivement de vérifier plusieurs empreintes et de parcourir les répertoires de façon récursive.

Si TypeScript 5.9 ou version ultérieure est installé localement, vous pouvez vérifier les types avec cette commande.

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
