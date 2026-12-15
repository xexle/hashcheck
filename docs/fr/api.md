# API de vérification

[English](../api.md) · [简体中文](../zh-CN/api.md) · [Español](../es/api.md) · [Português](../pt-BR/api.md) · [Deutsch](../de/api.md) · **Français** · [Русский](../ru/api.md) · [한국어](../ko/api.md)

[Accueil](../../README.fr.md) · [OpenAPI](../../openapi/openapi.yaml) · [Documentation du service](https://hashcheck.xexle.com/api?lang=fr)

La consultation publique à l’adresse `https://hashcheck.xexle.com/api/check` est gratuite et ne nécessite aucune authentification. Utilisez des paramètres d’URL avec GET ou des champs de formulaire avec POST. Privilégiez POST pour éviter que les empreintes figurent dans l’URL. Envoyez un formulaire. Le service n’accepte pas de corps de requête au format JSON.

## Requête

Cette commande envoie une véritable requête pour vérifier l’empreinte SHA-256 des trois octets `abc`.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| Champ | Obligatoire | Valeur |
| --- | --- | --- |
| `hashes` | Oui | De 1 à 100 empreintes SHA-256 de 64 caractères hexadécimaux chacune, séparées par des virgules. |
| `include_missing` | Non | La valeur `1` demande un code explicite pour chaque empreinte acceptée. Par défaut, seules les correspondances figurent dans la réponse. |
| `found_only` | Non | Ancienne option. La valeur `0` demande également les résultats complets. Préférez `include_missing=1`. |

Le service accepte aussi les caractères d’espacement et les points-virgules comme séparateurs. Il convertit les valeurs en minuscules, ignore les entrées non valides, élimine les doublons et s’arrête une fois la limite atteinte. Validez toutes les entrées avant l’envoi et divisez les longues listes en lots. Ne combinez pas les champs de formulaire avec les paramètres d’URL. Il suffit de spécifier `include_missing=1` ou `found_only=0` pour obtenir les résultats complets.

## Réponse

Voici un exemple de réponse complète pour une empreinte sans correspondance. Les entrées du service peuvent changer.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

L’objet `data` associe chaque empreinte renvoyée à un [code d’origine](response-codes.md). En mode par défaut, une vérification menée à terme sans correspondance renvoie `{"status":true,"data":{}}`.

## Erreurs et limites

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. Interrompez le traitement en cas de panne réseau, de code HTTP indiquant un échec ou de JSON non valide.
2. Vérifiez que `status` a la valeur booléenne `true`. Si `message` contient du texte, considérez la vérification comme incomplète même si le statut est positif. Le service peut répondre ainsi en cas de données non valides, de dépassement de la limite de fréquence ou de blocage de l’accès.
3. En mode complet, vérifiez que chaque empreinte demandée est associée à un entier compris entre 0 et 3. Si un résultat manque, la vérification est incomplète.
4. Respectez le [délai entre les requêtes](limits.md). En cas de refus d’accès, arrêtez les requêtes. Une erreur ne permet pas de conclure à l’absence de correspondance.

Les exemples effectuent uniquement des opérations de lecture. L’[API des validateurs](validators.md) explique comment transmettre des entrées et renouveler les identifiants d’accès.
