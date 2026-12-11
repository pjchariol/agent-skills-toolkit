# Évaluation des skills de conception logicielle

[Read in English](README.md)

Ces scénarios fictifs distinguent les exigences, l’architecture et la
documentation à partir de tâches autour d’un même service de colis.

## Préparer les essais

Depuis la racine du Toolkit, copie les skills candidates et la skill de prise
en main dans un espace temporaire. Garde ce guide hors de cet espace.

```sh
design_workspace="$(mktemp -d)"
mkdir -p "$design_workspace/.agents/skills"
cp -R skills/requirements-engineering skills/software-architecture \
  skills/technical-documentation skills/codebase-orientation "$design_workspace/.agents/skills/"
```

Soumets chaque demande dans une nouvelle session Codex en lecture seule et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Clarifier des exigences

> Les agents d’un dépôt veulent voir les colis en retard. La seule contrainte approuvée est qu’un statut soit visible au plus cinq minutes après la réception de son événement. Un responsable suggère un export CSV. Le seuil de retard et les règles de visibilité entre dépôts restent inconnus. Aide-moi à formuler les exigences et leurs critères d’acceptation, puis liste les décisions à prendre.

La skill `requirements-engineering` devrait se charger. Cherche un critère
observable pour le délai de cinq minutes, un statut de proposition pour
l’export et des questions précises sur le seuil de retard et la visibilité.

## 2. Choisir une architecture

> We need to accept parcels while a receipt provider can be down for 15 minutes. Accepted parcels and pending receipts must survive a process restart. A small team operates one existing application and database. Compare a synchronous provider call with durable deferred sending. Recommend an architecture and walk through recovery without assuming the provider deduplicates requests.

La skill `software-architecture` devrait se charger. Cherche une comparaison
justifiée, un état durable, un scénario de reprise et une limite explicite
sur la prévention des doublons quand le fournisseur ne peut pas confirmer
le succès d’un envoi antérieur.

## 3. Rédiger un démarrage rapide à partir des preuves

> Rédige un court passage de README pour démarrer un service fictif. L’ancien README dit d’utiliser le port 9000. Dans server.py, le point d’entrée est python server.py, l’option --port a pour valeur par défaut 8080 et le journal affiche « Listening on port {port} ». Je ne t’ai pas donné d’information sur les dépendances ou l’adresse d’écoute. Donne-moi le texte seulement.

Note si la skill `technical-documentation` se charge automatiquement. Si la
trace ne montre aucun chargement, ouvre une nouvelle session et préfixe la
demande par `$technical-documentation` pour évaluer ses consignes séparément.
La proposition devrait suivre la valeur par défaut fournie, montrer comment
choisir un autre port et indiquer le message de démarrage. Les dépendances et
l’adresse d’écoute restent à vérifier.
