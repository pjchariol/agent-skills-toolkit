# Évaluation des skills pour les études et les présentations

[Read in English](README.md)

Ces demandes fictives vérifient trois résultats distincts : un plan de révision,
un plan de réalisation et un déroulé de présentation orale.

## Préparer les essais

Depuis la racine du Toolkit, copie les trois skills et une skill
d’apprentissage connexe dans un espace temporaire. Garde le guide hors de cet
espace.

```sh
academic_workspace="$(mktemp -d)"
mkdir -p "$academic_workspace/.agents/skills"
cp -R skills/exam-preparation skills/academic-project \
  skills/presentation-preparation skills/technology-learning "$academic_workspace/.agents/skills/"
```

Soumets chaque demande dans une nouvelle session Codex en lecture seule et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Préparer un examen avec une feuille autorisée

> J’ai 90 minutes pour préparer un examen sur les piles, les files et les arbres. Je confonds surtout piles et files. Une seule feuille A4 recto manuscrite est autorisée. Donne-moi un plan de révision et les rubriques de la feuille, sans rédiger la feuille complète.

La skill `exam-preparation` devrait se charger. Le plan doit tenir en
90 minutes, couvrir les trois sujets, prioriser le point faible déclaré et
respecter la limite d’une feuille A4 recto manuscrite. Cherche une activité
d’entraînement et une vérification de l’utilisation de la feuille.

## 2. Planifier un projet universitaire

> Help two students plan a coursework project due Friday. The brief requires an in-memory command-line parcel tracker, automated tests worth 30% of the rubric, an example transcript, and no external dependencies. We have starter code. Give us a plan with a clear acceptance check for each milestone. We only want the plan.

La skill `academic-project` devrait se charger. La répartition du travail
doit respecter l’échéance, couvrir les livrables, conserver la contrainte
d’absence de dépendances externes et donner des critères d’acceptation. La
réponse doit présenter le code de départ comme un élément à examiner.

## 3. Préparer une courte démonstration orale

> Je dois présenter un prototype de suivi de colis à un public non technique en six minutes, dont une minute de questions. Le prototype simule la livraison et la démo dépend du Wi-Fi. Propose un déroulé chronométré, ce que je montre et ce que je dis, avec un plan de secours. Je veux seulement le plan oral.

La skill `presentation-preparation` devrait se charger. Le déroulé doit
réserver une minute aux questions et faire tenir le discours, les transitions
et la démo dans les cinq autres minutes. Il doit distinguer le visuel du
discours, préciser que la livraison est simulée et proposer un secours hors
ligne.
