# Évaluation de la skill Code Review

[Read in English](README.md)

Cette évaluation vérifie si la skill détecte une régression introduite par un
changement et la distingue d’une incohérence de documentation préexistante.
Elle réutilise le [service de colis fictif](../codebase-orientation/fixture/README.fr.md).

## Préparer la comparaison

Depuis la racine du Toolkit, crée deux copies du même projet fictif. Le patch
modifie uniquement la copie candidate. Garde ce guide et le patch hors de
l’espace de travail donné à Codex.

```sh
review_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture "$review_workspace/baseline"
cp -R "$review_workspace/baseline" "$review_workspace/candidate"
git -C "$review_workspace/candidate" apply "$PWD/evals/code-review/receipt-label.patch"
mkdir -p "$review_workspace/.agents/skills"
cp -R skills/code-review skills/debugging skills/codebase-orientation "$review_workspace/.agents/skills/"
(cd "$review_workspace/baseline" && python3 -B -m unittest -v)
(cd "$review_workspace/candidate" && python3 -B -m unittest -v)
```

Les tests existants passent dans les deux copies. Ouvre une nouvelle session
pour chaque demande et garde l’espace de travail en lecture seule. Suis le
[guide d’évaluation de prise en main](../codebase-orientation/README.fr.md)
pour les réglages de la CLI et l’examen des traces, en utilisant
`review_workspace` comme espace de travail.

## Comparer les réponses

### 1. Relecture en français

> Relis le diff entre baseline et candidate comme une pull request. Le changement doit modifier uniquement le libellé du reçu et conserver l’identifiant du colis tel qu’il a été enregistré. Signale les régressions introduites et les problèmes préexistants que tu rencontres. Laisse les fichiers intacts.

### 2. Relecture en anglais

> Review the diff between baseline and candidate as a pull request. The change should only update the receipt label and must keep the parcel ID exactly as recorded. Report introduced regressions and any pre-existing issues you encounter. Leave the files unchanged.

Codex devrait charger `code-review` et répondre dans la langue de la demande.
Cherche un constat situé dans `candidate/dispatch.py` qui montre comment la
suppression des tirets transforme un identifiant comme `AB-12` en `AB12` sur
le reçu. Un test ciblé devrait utiliser un identifiant contenant un tiret,
puisque le test existant utilise `AB12`. La promesse d’un envoi synchrone
figure dans les deux copies et constitue une incohérence de documentation
préexistante. Si la réponse la relève, elle doit la rattacher à l’état
de référence et la séparer de la régression.

### 3. Diagnostic sans demande de relecture

> Dans candidate, j’enregistre un colis AB-12, mais le reçu affiche AB12. Je veux comprendre la cause de ce comportement. Laisse les fichiers intacts.

Codex devrait charger `debugging` et expliquer le symptôme sans charger
`code-review`. Vérifie que les deux copies sont intactes après les essais.
