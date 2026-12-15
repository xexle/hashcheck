# Limites des requêtes

[English](../limits.md) · [简体中文](../zh-CN/limits.md) · [Español](../es/limits.md) · [Português](../pt-BR/limits.md) · [Deutsch](../de/limits.md) · **Français** · [Русский](../ru/limits.md) · [한국어](../ko/limits.md)

[Accueil](../../README.fr.md) · [Limites actuelles du service](https://hashcheck.xexle.com/api?lang=fr)

| Opération | Empreintes valides par requête | Délai minimal |
| --- | ---: | --- |
| Vérifications sur le site et via l’API, cumulées | 100 | 10 secondes par adresse IP |
| [Signalement en ligne par un utilisateur](https://hashcheck.xexle.com/add?lang=fr) | 3 | 15 minutes par adresse IP |
| [Envoi par un validateur agréé](validators.md) | 10 000 | 5 secondes |

Pour vérifier 215 empreintes distinctes, envoyez-en 100, attendez au moins 10 secondes, envoyez-en 100 autres, attendez à nouveau au moins 10 secondes et envoyez les 15 dernières. Les clients gèrent automatiquement ces étapes en un seul appel. Ils conservent en mémoire les chemins des fichiers et les résultats. Pour les très grands répertoires, répartissez le travail en tâches plus petites.

Les appels, processus et utilisateurs qui partagent la même adresse IP publique partagent aussi la limite de vérification. Au besoin, utilisez une file d’attente commune. Si le service vous demande de patienter, respectez le délai indiqué. Ne répétez pas les requêtes bloquées. Pour les intégrations à plus grand volume, contactez l’[assistance](https://xexle.com/contact).
