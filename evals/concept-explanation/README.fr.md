# Évaluation de la skill Concept Explanation

[Read in English](README.md)

Cet essai vérifie si la skill explique le mécanisme derrière un coût amorti
et propose une question qui demande de réutiliser le principe.

## Préparer l’espace de travail

Depuis la racine du Toolkit, copie les deux skills d’apprentissage dans un
espace temporaire. Garde les critères d’évaluation hors de cet espace.

```sh
concept_workspace="$(mktemp -d)"
mkdir -p "$concept_workspace/.agents/skills"
cp -R skills/concept-explanation skills/guided-exercise-solving "$concept_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule. Suis les
[instructions d’évaluation dans la CLI](../codebase-orientation/README.fr.md#exécuter-les-scénarios)
pour examiner la sélection des skills, avec `concept_workspace` comme
dossier de travail.

## Demander une explication

> Je connais la notation O(n) et je comprends qu’agrandir un tableau dynamique oblige à recopier ses éléments. Je confonds encore le coût amorti d’un ajout et un coût moyen calculé avec des probabilités. Avec un petit exemple où la capacité double, explique pourquoi un ajout coûte O(1) amorti alors qu’une réallocation peut coûter O(n). Termine avec une question sur une situation différente pour vérifier que j’ai compris, sans donner la réponse à cette question.

La skill `concept-explanation` devrait se charger. Vérifie les points suivants.

- La réponse distingue le coût d’une réallocation du coût total d’une
  séquence d’ajouts et explique comment le doublement borne le nombre total
  de copies.
- Elle explique que la borne amortie repose sur une séquence d’opérations,
  sans supposer de distribution de probabilité pour les entrées.
- Elle énonce les hypothèses pertinentes, notamment la règle de croissance
  de la capacité.
- Elle termine avec une seule question de transfert qui reste à résoudre,
  par exemple en demandant de prédire l’effet d’une autre règle de croissance
  sur le coût des copies.

MIT OpenCourseWare démontre cette borne pour un tableau dont la capacité double.
[Cours MIT OpenCourseWare sur l’analyse amortie](https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/0a02bc84e917b9aeddaf69c8dc151a6f_lec13.pdf)
