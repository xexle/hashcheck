# C# / .NET

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md)

[Démarrage rapide](../../docs/fr/quick-start.md)

Utilisez le SDK .NET 10 et lancez `dotnet build -c Release` dans ce répertoire. Sous macOS et Linux, le client utilise l’utilitaire système `test` pour distinguer les fichiers vides des tubes nommés.

## Exécution depuis ce répertoire

Choisissez une commande et indiquez votre chemin ou votre empreinte à la place de la valeur d’exemple.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

L’outil en ligne de commande affiche un objet JSON contenant les [codes de résultat](../../docs/fr/response-codes.md) numériques. Les clés sont les empreintes en minuscules pour `hash` et les chemins locaux pour `file` et `dir`. Avec `dir`, chaque chemin inclut le répertoire indiqué. En cas d’échec, l’outil écrit un message sur la sortie d’erreur standard et renvoie un code de sortie non nul.

Le client envoie uniquement des empreintes SHA-256, par lots de 100 valeurs distinctes au maximum. Il attend 10 secondes entre les lots. Espacez aussi les appels distincts depuis la même adresse IP [d’au moins 10 secondes](../../docs/fr/limits.md).

## Exemple d’intégration

Dans votre autre projet .NET 10, ajoutez une référence au projet [HashCheck.csproj](HashCheck.csproj).

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` renvoie les codes indexés par empreinte en minuscules. `CheckDirectoryAsync(string)` renvoie les codes par chemin de fichier, répertoire indiqué compris. `HashCheck.HashFileAsync(string)` calcule l’empreinte SHA-256 localement sans envoyer de requête.

Toutes les méthodes asynchrones acceptent un jeton d’annulation. Une exception indique que la vérification a échoué.
