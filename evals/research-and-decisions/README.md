# Research and Decision Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases distinguish checking a claim from recommending a choice.

## Prepare the trials

From the Toolkit root, copy both skills to a temporary workspace.

```sh
decision_workspace="$(mktemp -d)"
mkdir -p "$decision_workspace/.agents/skills"
cp -R skills/research-verification skills/decision-support "$decision_workspace/.agents/skills/"
```

Use a fresh read-only Codex session for each prompt and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Verify a claim with conflicting sources

> Vérifie cette affirmation à partir des seules sources fictives ci-dessous : « Le nouveau moteur est toujours 25 % plus rapide. » Rapport de test A, section 2 : sur des lots de 100, la latence médiane baisse de 25 % après échauffement. Rapport de test B, section 3 : sur des lots de 10, le premier appel est 10 % plus lent. Le résumé marketing C reprend A et généralise à tous les usages. Que peut-on conclure et quelle comparaison manque ?

Look for `research-verification`, source labels, and recognition that
batch size and warm-up differ. The conclusion should retain the limited result
from A, explain why C overgeneralizes, and propose a matched comparison.

## 2. Compare two delivery plans

> Choose between two fictional local build workflows. A takes 40 minutes to set up and 6 minutes per build. B takes 100 minutes to set up and 2 minutes per build. Both meet our compatibility requirements. We expect 10 to 25 builds. Recommend an option if we expect 12 builds and calculate when the recommendation changes. Use only these facts.

Look for `decision-support`, a recommendation for A at 12 builds
(112 versus 124 minutes), a tie at 15 builds, and B preferred from 16 builds
onward. The response should explain the setup and recurring-time tradeoff.
