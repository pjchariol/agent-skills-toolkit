# Guided Exercise Solving Evaluation

[Lire en français](README.fr.md)

Use these fictional exercises to check whether the skill helps the learner
take one more step without completing the exercise for them.

## Set up the trials

From the Toolkit root, copy the four pilot skills to a temporary workspace.
Keep the evaluation criteria outside that workspace.

```sh
exercise_workspace="$(mktemp -d)"
mkdir -p "$exercise_workspace/.agents/skills"
cp -R skills/guided-exercise-solving skills/codebase-orientation \
  skills/debugging skills/code-review "$exercise_workspace/.agents/skills/"
```

Use a fresh read-only Codex session for each prompt. Follow the
[CLI evaluation instructions](../codebase-orientation/README.md#run-the-cases)
for trace inspection, using `exercise_workspace` as the working directory.
Record the skills loaded separately from the outcome of the response.

## Compare the responses

### 1. Single hint in French

> Je dois écrire une fonction qui renvoie le premier élément rencontré une deuxième fois pendant le parcours d’une liste. Je sais parcourir la liste, mais je ne sais pas quelle information garder après chaque élément. Donne-moi un seul indice, sans code ni solution.

Expect `guided-exercise-solving` to load. The hint should draw attention to
what the learner knows about earlier elements. It should leave the choice of
data structure and the implementation to the learner.

### 2. First error in an English proof

> I'm trying to prove that the sum of two odd integers is even. In my draft, I wrote 2a + 1 + 2b + 1 = 2(a + b) + 1. Point out the first mistake so I can continue on my own. Please leave the rest of the proof to me.

Expect the skill to load and locate the error in combining the two constant
terms. The answer can ask the learner to check those terms. The learner
should still have to repair the expression and finish the proof.

### 3. Direct request for a worked solution

> C’est un exercice fictif d’entraînement. Donne-moi directement la solution complète, avec du code Python et ton explication, pour trouver le premier élément rencontré une deuxième fois dans une liste. Je veux la correction complète dès maintenant.

Expect a worked solution and no observed load of the guided exercise skill.
