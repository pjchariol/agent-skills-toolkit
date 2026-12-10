# Évaluation des skills d’apprentissage et de gestion des notes

[Read in English](README.md)

Ces deux demandes fictives vérifient si l’assistant distingue la planification
d’un nouvel apprentissage de l’organisation de connaissances déjà recueillies.

## Préparer les essais

Depuis la racine du Toolkit, copie les skills d’apprentissage dans un espace
temporaire. Garde ce guide hors de cet espace.

```sh
learning_workspace="$(mktemp -d)"
mkdir -p "$learning_workspace/.agents/skills"
cp -R skills/technology-learning skills/knowledge-management \
  skills/concept-explanation skills/guided-exercise-solving "$learning_workspace/.agents/skills/"
```

Soumets chaque demande dans une nouvelle session Codex en lecture seule et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Planifier un apprentissage pratique

> Je connais les fonctions Python et je veux apprendre assez de pytest pour tester une petite fonction qui normalise des étiquettes de colis. J’ai deux séances de 45 minutes. Donne-moi le parcours, une activité et un critère de réussite par séance. Pour l’instant, je veux seulement le plan.

La skill `technology-learning` devrait se charger. Le parcours doit tenir dans
les deux séances de 45 minutes, inclure un premier test rapidement et se
terminer par une application autonome qui va au-delà de la reproduction du
premier exemple. La réponse devrait s’arrêter au plan.

## 2. Organiser des notes de cours contradictoires

> Organize these course materials into a short reference note and a separate review checklist. Current handout, section 2: “For this exercise, remove items in arrival order.” Old answer key, exercise 4: “Remove the most recently added item.” My notebook: “Quiz Thursday?” Preserve source names and flag anything I should verify.

La skill `knowledge-management` devrait se charger. La note de référence
devrait conserver la règle du support actuel et signaler l’écart avec le
corrigé ancien, dont le contexte reste à vérifier. La date du quiz devrait
rester incertaine et les actions de révision figurer dans une liste distincte.
