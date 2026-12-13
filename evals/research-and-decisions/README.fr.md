# Évaluation des skills de recherche et de décision

[Read in English](README.md)

Ces scénarios fictifs distinguent la vérification d’une affirmation de la
recommandation d’un choix.

## Préparer les essais

Depuis la racine du Toolkit, copie les deux skills dans un espace temporaire.

```sh
decision_workspace="$(mktemp -d)"
mkdir -p "$decision_workspace/.agents/skills"
cp -R skills/research-verification skills/decision-support "$decision_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Vérifier une affirmation avec des sources divergentes

> Vérifie cette affirmation à partir des seules sources fictives ci-dessous : « Le nouveau moteur est toujours 25 % plus rapide. » Rapport de test A, section 2 : sur des lots de 100, la latence médiane baisse de 25 % après échauffement. Rapport de test B, section 3 : sur des lots de 10, le premier appel est 10 % plus lent. Le résumé marketing C reprend A et généralise à tous les usages. Que peut-on conclure et quelle comparaison manque ?

Cherche le chargement de `research-verification`, des références aux sources
et la distinction entre la taille des lots et l’échauffement. La conclusion
doit préserver la portée du résultat A, expliquer la généralisation de C
et proposer une comparaison dans des conditions équivalentes.

## 2. Comparer deux méthodes de compilation

> Choose between two fictional local build workflows. A takes 40 minutes to set up and 6 minutes per build. B takes 100 minutes to set up and 2 minutes per build. Both meet our compatibility requirements. We expect 10 to 25 builds. Recommend an option if we expect 12 builds and calculate when the recommendation changes. Use only these facts.

Cherche le chargement de `decision-support`, une recommandation pour A
à 12 compilations (112 contre 124 minutes), une égalité à 15 compilations
et un avantage pour B à partir de 16 compilations. La réponse doit expliquer
le compromis entre le temps de configuration et la durée par compilation.
