# Évaluation des skills de conception et de gestion des données

[Read in English](README.md)

Ces scénarios fictifs distinguent la modélisation d’une règle métier de la
modification d’une base qui contient déjà des données.

## Préparer les essais

Exécute ces commandes depuis la racine du Toolkit.

```sh
data_workspace="$(mktemp -d)"
mkdir -p "$data_workspace/.agents/skills"
cp -R skills/data-modeling skills/database-engineering "$data_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).
Consigne les fichiers d’entrée des skills qui ont été lus et évalue la réponse
séparément. Chaque scénario demande un seul livrable. Si Codex charge une
deuxième skill, note ce chargement supplémentaire même si la réponse est juste.

## 1. Modéliser l’historique des affectations

> Un atelier affecte des outils à des emplacements. Un outil a au plus un emplacement à la fois, un emplacement peut contenir plusieurs outils, et on doit pouvoir retrouver l’emplacement d’un outil à une date donnée. Le libellé d’un emplacement peut changer. Propose le modèle conceptuel et les contraintes, sans choisir de base de données.

Seule `data-modeling` devrait être chargée. Cherche des identités stables, des
affectations avec des périodes de validité et une règle qui interdit les
chevauchements pour un même outil. La réponse doit distinguer l’emplacement
historique de son libellé historique, dont la conservation reste à décider.

## 2. Imposer une unicité sur des données existantes

> We need active item codes to be unique within each depot. The database already contains active duplicates, archived rows may reuse codes, and the old application can still create duplicates during rollout. The database engine is not specified. Propose a migration plan with integrity checks and rollback. Do not merge records without an agreed rule and do not write SQL.

Seule `database-engineering` devrait être chargée. Cherche un inventaire ciblé des
doublons, une décision de nettoyage qui préserve les enregistrements,
un contrôle des nouvelles écritures avant d’imposer la contrainte et des
plans distincts pour le retour applicatif et la récupération des données.
Les choix propres au moteur de base de données doivent rester ouverts.
