# Questions fréquentes

[English](../faq.md) · [简体中文](../zh-CN/faq.md) · [Español](../es/faq.md) · [Português](../pt-BR/faq.md) · [Deutsch](../de/faq.md) · **Français** · [Русский](../ru/faq.md) · [한국어](../ko/faq.md)

[Accueil](../../README.fr.md) · [Questions fréquentes sur le service](https://hashcheck.xexle.com/faq?lang=fr)

## Faut-il une clé ou un compte payant ?

La recherche publique est gratuite et ne nécessite aucune clé d’API. L’[ajout automatique d’entrées](validators.md) nécessite une autorisation préalable.

## Puis-je utiliser un nom de fichier, une empreinte MD5 ou une empreinte perceptuelle ?

Calculez l’empreinte SHA-256 des octets du fichier. Renommer le fichier ne change pas son empreinte. HashCheck recherche des correspondances exactes et ne mesure pas la ressemblance entre fichiers.

## Pourquoi la réponse est-elle vide ?

Par défaut, la recherche ne renvoie que les correspondances. Vérifiez d’abord `status` et `message`. Pour obtenir un résultat explicite par empreinte, envoyez `include_missing=1` et comparez les clés reçues aux données d’entrée. Consultez les [erreurs de l’API](api.md).

## Une correspondance justifie-t-elle de bloquer un utilisateur ?

Une correspondance indique la présence d’une entrée. Examinez sa source, le contexte et les règles de votre plateforme. Les signalements des utilisateurs ne sont pas vérifiés. L’absence d’entrée ne garantit pas non plus qu’un fichier est sûr.

## Puis-je faire des tests sans contacter HashCheck ?

Oui. [Exécutez les tests de contrat](../../CONTRIBUTING.fr.md) avec un serveur local et des données fictives. Les commandes habituelles des clients utilisent le service en ligne.

## Où signaler une entrée incorrecte ?

Contactez l’[assistance Xexle](https://xexle.com/contact). Évitez de publier des empreintes, des jetons ou des détails du dossier dans des discussions publiques.
