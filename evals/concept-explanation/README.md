# Concept Explanation Evaluation

[Lire en français](README.fr.md)

This short trial checks whether the skill explains the mechanism behind an
amortized bound and offers a question that tests transfer.

## Prepare the workspace

From the Toolkit root, copy the two learning skills to a temporary workspace.
Keep the evaluation criteria outside that workspace.

```sh
concept_workspace="$(mktemp -d)"
mkdir -p "$concept_workspace/.agents/skills"
cp -R skills/concept-explanation skills/guided-exercise-solving "$concept_workspace/.agents/skills/"
```

Use a fresh read-only Codex session. Follow the
[CLI evaluation instructions](../codebase-orientation/README.md#run-the-cases)
for tracing skill selection, using `concept_workspace` as the working directory.

## Ask for an explanation

> Je connais la notation O(n) et je comprends qu’agrandir un tableau dynamique oblige à recopier ses éléments. Je confonds encore le coût amorti d’un ajout et un coût moyen calculé avec des probabilités. Avec un petit exemple où la capacité double, explique pourquoi un ajout coûte O(1) amorti alors qu’une réallocation peut coûter O(n). Termine avec une question sur une situation différente pour vérifier que j’ai compris, sans donner la réponse à cette question.

Expect `concept-explanation` to load and the answer to do the following.

- Distinguish the cost of a single resize from the total cost of a sequence of
  appends and explain how doubling bounds the total copying cost.
- Explain that the amortized bound uses a sequence of operations without
  assuming a probability distribution over the inputs.
- State the relevant assumptions, including the growth rule for capacity.
- End with one unanswered transfer question, such as predicting how a
  different growth policy changes the copying cost.

MIT OpenCourseWare derives the bound for a dynamic table that doubles in size.
[MIT OpenCourseWare lecture on amortized analysis](https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/0a02bc84e917b9aeddaf69c8dc151a6f_lec13.pdf)
