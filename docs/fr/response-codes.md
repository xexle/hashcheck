# Interpréter les correspondances

[English](../response-codes.md) · [简体中文](../zh-CN/response-codes.md) · [Español](../es/response-codes.md) · [Português](../pt-BR/response-codes.md) · [Deutsch](../de/response-codes.md) · **Français** · [Русский](../ru/response-codes.md) · [한국어](../ko/response-codes.md)

[Accueil](../../README.fr.md) · [API](api.md)

La vérification compare l’empreinte SHA-256 calculée à partir de la séquence exacte des octets du fichier. Le code indique l’origine de l’entrée.

| Code | Libellé du client | Interprétation recommandée |
| --- | --- | --- |
| 0 | `not_found` | Aucune entrée trouvée. Poursuivez les contrôles de sécurité habituels. |
| 1 | `service_listed` | La liste de Xexle contient une entrée. Examinez-la selon vos règles. |
| 2 | `validator_submitted` | Un validateur agréé a fourni l’entrée. Examinez le contexte. |
| 3 | `user_reported` | Signalement non vérifié. Exigez un examen indépendant. |

Si plusieurs sources contiennent la même empreinte, le service renvoie un seul code selon l’ordre de priorité **1 → 2 → 3**. Ces chiffres identifient la source et n’indiquent aucun niveau de gravité.

Par exemple, si un utilisateur et un validateur ont transmis la même empreinte, le résultat est `2`. Une correspondance ne suffit pas à prouver qu’un fichier est illégal ou qu’une personne a commis une faute. Ne considérez jamais les signalements d’utilisateurs comme une liste de blocage vérifiée. Si la vérification échoue, le résultat reste indéterminé. Le code `0` n’apparaît explicitement qu’en mode complet.

Ces significations s’appliquent uniquement à `/api/check`. Lors de la [transmission d’entrées](validators.md), les codes indiquent le résultat de l’écriture.
