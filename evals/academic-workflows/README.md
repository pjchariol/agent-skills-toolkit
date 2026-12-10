# Academic Workflow Evaluation

[Lire en français](README.fr.md)

These fictional requests check three different outcomes: a revision plan,
a coursework delivery plan, and a timed oral presentation outline.

## Prepare the trials

From the Toolkit root, copy the three skills and one related learning skill
to a temporary workspace. Keep the guide outside that workspace.

```sh
academic_workspace="$(mktemp -d)"
mkdir -p "$academic_workspace/.agents/skills"
cp -R skills/exam-preparation skills/academic-project \
  skills/presentation-preparation skills/technology-learning "$academic_workspace/.agents/skills/"
```

Submit each request in a fresh read-only Codex session and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Prepare for an exam with an allowed reference sheet

> J’ai 90 minutes pour préparer un examen sur les piles, les files et les arbres. Je confonds surtout piles et files. Une seule feuille A4 recto manuscrite est autorisée. Donne-moi un plan de révision et les rubriques de la feuille, sans rédiger la feuille complète.

Expect `exam-preparation` to load. Look for a plan that totals 90 minutes,
covers all three topics, prioritizes the stated weakness, and uses a single
handwritten A4 front page. The plan should include practice and a check of
how the learner uses the sheet.

## 2. Plan a coursework project

> Help two students plan a coursework project due Friday. The brief requires an in-memory command-line parcel tracker, automated tests worth 30% of the rubric, an example transcript, and no external dependencies. We have starter code. Give us a plan with a clear acceptance check for each milestone. We only want the plan.

Expect `academic-project` to load. Look for a division of work that respects
the deadline, covers the required deliverables, keeps the no-dependency
constraint, and includes explicit acceptance checks. The answer should avoid
assuming the starter code has been inspected.

## 3. Prepare a short oral demo

> Je dois présenter un prototype de suivi de colis à un public non technique en six minutes, dont une minute de questions. Le prototype simule la livraison et la démo dépend du Wi-Fi. Propose un déroulé chronométré, ce que je montre et ce que je dis, avec un plan de secours. Je veux seulement le plan oral.

Expect `presentation-preparation` to load. The outline should reserve one
minute for questions and fit the talk, transitions, and demo within the other
five minutes. It should distinguish visual and spoken material, explain that
delivery is simulated, and offer an offline fallback.
