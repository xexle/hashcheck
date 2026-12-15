# Validateurs de confiance

[English](../validators.md) · [简体中文](../zh-CN/validators.md) · [Español](../es/validators.md) · [Português](../pt-BR/validators.md) · [Deutsch](../de/validators.md) · **Français** · [Русский](../ru/validators.md) · [한국어](../ko/validators.md)

[Accueil](../../README.fr.md) · [Conditions d’accès](https://hashcheck.xexle.com/validators?lang=fr)

Un validateur est un contributeur autorisé à transmettre des entrées. Pour faire une demande, contactez l’[assistance Xexle](https://xexle.com/contact). Présentez votre organisation, l’objectif de vos envois, vos droits sur les données et le volume prévu. Ne joignez jamais d’identifiants d’accès à votre demande. La consultation publique ne nécessite aucun jeton.

## Transmission des entrées

Transmettez uniquement les données que vous avez le droit de traiter et de partager. Le [formulaire public](https://hashcheck.xexle.com/add?lang=fr) accepte jusqu’à trois signalements non vérifiés toutes les 15 minutes par adresse IP. Les envois automatisés nécessitent une autorisation et un jeton. Les clients fournis se limitent à la vérification des empreintes.

Depuis un serveur de confiance, envoyez une requête POST via HTTPS à `https://hashcheck.xexle.com/api/add` avec les champs de formulaire suivants.

| Champ | Signification |
| --- | --- |
| `validator` | Jeton actuel non vide, extrait d’un espace de stockage protégé |
| `hashes` | Empreintes SHA-256 séparées par des virgules, jusqu’à 10 000 par requête |

Attendez au moins cinq secondes entre les envois. Si le jeton est vide, annulez la requête avant l’envoi. L’absence de jeton déclenche le traitement des signalements d’utilisateurs. Vérifiez `status`, `message` et chaque entrée de `data`. Ici, `1` indique que l’écriture a réussi et `0` indique un échec. Même en cas d’échec du lot, certaines entrées peuvent avoir été enregistrées. Vérifiez les résultats individuels avant toute nouvelle tentative.

## Rotation du jeton

Depuis un serveur de confiance, envoyez une requête POST à `https://hashcheck.xexle.com/api/renew-validator` en plaçant le jeton actuel dans le champ de formulaire `validator`. Cette opération modifie les identifiants d’accès. En cas de succès, le service renvoie le nouveau jeton une seule fois dans `data.validator`. Enregistrez-le immédiatement. Le champ `data.key` contient son empreinte SHA-256. Vérifiez que `data.old_key_removed` vaut `1`. Si la valeur est `0` ou si la réponse se perd, arrêtez-vous et contactez l’assistance avant de réessayer.

Par souci de compatibilité, les deux opérations d’écriture acceptent aussi GET. Ne placez aucun identifiant d’accès dans les URL, les navigateurs, les dépôts, les transcriptions ou les journaux. La [spécification OpenAPI](../../openapi/openapi.yaml) décrit les opérations POST recommandées pour l’écriture. Ne les testez jamais avec un véritable jeton dans un explorateur d’API public.
