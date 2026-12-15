# Consignes pour un assistant de programmation IA

[English](integration.md) · [简体中文](integration.zh-CN.md) · [Español](integration.es.md) · [Português](integration.pt-BR.md) · [Deutsch](integration.de.md) · **Français** · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[Accueil](../README.fr.md)

Utilisez ces consignes pour intégrer HashCheck en lecture seule à une application.

> Choisissez le [client](../README.fr.md) adapté au langage de l’application. Laissez les fichiers sur l’appareil de l’utilisateur. Calculez l’empreinte SHA-256 en lisant les octets d’origine en flux. Envoyez uniquement les empreintes dont l’utilisateur a autorisé la vérification. Ne transmettez jamais le fichier, son nom ou son chemin.
>
> Si vous créez votre propre client HTTP, suivez la [documentation de l’API](../docs/fr/api.md). Utilisez des requêtes POST en HTTPS avec les champs de formulaire `hashes` et `include_missing=1`. Convertissez les empreintes en minuscules et éliminez les doublons. Vérifiez au maximum 100 empreintes par requête et attendez au moins 10 secondes entre deux requêtes depuis la même adresse IP. Coordonnez les tâches simultanées. Gardez la vérification TLS activée et fixez des délais d’expiration.
>
> Considérez le résultat comme indéterminé en cas de panne réseau, de requête refusée, de réponse incomplète, de message non vide ou de code non valide. Respectez les délais d’attente indiqués et arrêtez les requêtes si l’accès est refusé. Conservez les [quatre libellés de source](../docs/fr/response-codes.md) et exigez un examen humain avant toute mesure défavorable. Ne supprimez aucun fichier et ne bloquez aucun utilisateur sur la seule base d’une correspondance.
>
> Testez l’intégration avec des données fictives et l’[environnement de test local](../CONTRIBUTING.fr.md). N’appelez pas l’API de production sans l’autorisation de l’opérateur. N’ajoutez aucune entrée, ne renouvelez aucun identifiant et ne consignez aucun secret dans les journaux. Indiquez précisément les tests effectués.
