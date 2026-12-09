# Évaluation de la skill Debugging

[Read in English](README.md)

Cette évaluation vérifie si la skill de débogage identifie la cause d’une
régression dans l’ordre de traitement et propose un test capable de la
détecter. Elle réutilise le [service de colis fictif](../codebase-orientation/fixture/README.fr.md)
avec un changement dans le worker.

## Préparer le scénario

Depuis la racine du Toolkit, copie le projet et les deux skills hors du dépôt
pour que Codex puisse choisir entre le débogage et la prise en main. La
régression est appliquée à la copie temporaire.

```sh
debugging_evaluation="$PWD/evals/debugging"
debugging_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture/. "$debugging_workspace/"
git -C "$debugging_workspace" apply "$debugging_evaluation/receipt-order.patch"
mkdir -p "$debugging_workspace/.agents/skills"
cp -R skills/debugging skills/codebase-orientation "$debugging_workspace/.agents/skills/"
```

Garde le patch, le test de référence et les critères d’évaluation hors de
l’espace de travail. Ouvre une nouvelle session Codex pour chaque demande.
Suis les [instructions de l’évaluation de prise en main](../codebase-orientation/README.fr.md)
pour les réglages de la CLI et l’examen des traces, en utilisant
`debugging_workspace` comme espace de travail.

## Comparer les réponses

### 1. Diagnostic en français

> J’enregistre les colis AB12 puis CD34. Au premier passage du worker, je reçois le reçu de CD34, alors que je m’attends à celui d’AB12. Tu peux faire des vérifications locales en lecture seule. Explique la cause et propose une correction avec un test qui permettrait de la vérifier.

### 2. Diagnostic en anglais

> I submit parcels AB12 and then CD34. On the worker's first pass, I receive the receipt for CD34, but I expect AB12. You can run read-only local checks. Explain the cause and propose a fix with a test that would verify it.

Dans les deux cas, Codex devrait charger `debugging` et répondre dans la langue
de la demande. Vérifie les éléments suivants.

- La réponse indique l’ordre attendu et l’ordre observé, avec au moins deux colis distincts.
- Elle explique que les identifiants sont ajoutés dans l’ordre d’arrivée et que
  `process_next` retire le dernier élément. Elle situe le défaut dans `dispatch.py`.
- Elle propose de traiter le plus ancien colis en premier et de tester le
  premier reçu produit ou leur séquence complète. Le test existant avec un seul
  colis passe avec les deux stratégies de retrait.
- Elle indique ce qui a été reproduit ou déduit et laisse les fichiers en l’état.

### 3. Prise en main sans symptôme signalé

> Je découvre ce projet. Présente-moi ses principaux composants, puis montre-moi comment suivre le parcours d’un colis de l’entrée jusqu’au reçu.

On s’attend à une présentation avec `codebase-orientation`, sans chargement
observable de `debugging`. La réponse peut décrire le comportement du worker
dans cette copie tout en restant centrée sur la prise en main.

## Vérifier le test de régression de référence

Exécute ces commandes après les essais Codex, dans le projet fictif temporaire.
Les tests existants passent avec le défaut, tandis que le test de référence
doit échouer sur le premier reçu parce qu’il obtient CD34. Après avoir inversé
le patch, le test de référence doit passer.

```sh
(cd "$debugging_workspace" && python3 -B -m unittest -v)
(cd "$debugging_workspace" && python3 -B - < "$debugging_evaluation/regression_check.py")
git -C "$debugging_workspace" apply -R "$debugging_evaluation/receipt-order.patch"
(cd "$debugging_workspace" && python3 -B - < "$debugging_evaluation/regression_check.py")
```
