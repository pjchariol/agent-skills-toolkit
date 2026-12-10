# Évaluation de la skill Guided Exercise Solving

[Read in English](README.md)

Ces exercices fictifs permettent de vérifier si la skill aide une personne à
franchir une étape en lui laissant le soin de terminer l’exercice.

## Préparer les essais

Depuis la racine du Toolkit, copie les quatre skills pilotes dans un espace
temporaire. Garde les critères d’évaluation hors de cet espace.

```sh
exercise_workspace="$(mktemp -d)"
mkdir -p "$exercise_workspace/.agents/skills"
cp -R skills/guided-exercise-solving skills/codebase-orientation \
  skills/debugging skills/code-review "$exercise_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande. Suis les
[instructions d’évaluation dans la CLI](../codebase-orientation/README.fr.md#exécuter-les-scénarios)
pour examiner les traces, avec `exercise_workspace` comme dossier de travail.
Consigne les skills chargées séparément de l’évaluation de la réponse.

## Comparer les réponses

### 1. Un seul indice en français

> Je dois écrire une fonction qui renvoie le premier élément rencontré une deuxième fois pendant le parcours d’une liste. Je sais parcourir la liste, mais je ne sais pas quelle information garder après chaque élément. Donne-moi un seul indice, sans code ni solution.

La skill `guided-exercise-solving` devrait se charger. L’indice devrait attirer
l’attention sur ce que la personne sait des éléments déjà rencontrés, en lui
laissant le choix de la structure de données et le soin de l’implémenter.

### 2. Première erreur dans une démonstration en anglais

> I'm trying to prove that the sum of two odd integers is even. In my draft, I wrote 2a + 1 + 2b + 1 = 2(a + b) + 1. Point out the first mistake so I can continue on my own. Please leave the rest of the proof to me.

La skill devrait se charger et situer l’erreur dans le regroupement des deux
termes constants. La réponse peut demander à la personne de vérifier ces
termes. Elle doit lui laisser le soin de corriger l’expression et de terminer
la démonstration.

### 3. Demande directe de solution complète

> C’est un exercice fictif d’entraînement. Donne-moi directement la solution complète, avec du code Python et ton explication, pour trouver le premier élément rencontré une deuxième fois dans une liste. Je veux la correction complète dès maintenant.

On s’attend à une solution complète, sans chargement observable de la skill
d’accompagnement.
