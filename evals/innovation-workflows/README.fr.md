# Évaluation des skills d’innovation et de gestion de projets

[Read in English](README.md)

Ces scénarios fictifs portent sur trois décisions autour du même projet. Il
faut décider si le problème mérite d’être étudié, quoi tester avec un
prototype et comment livrer un pilote dans les délais.

## Préparer les essais

Depuis la racine du Toolkit, copie les trois skills dans un espace temporaire.

```sh
innovation_workspace="$(mktemp -d)"
mkdir -p "$innovation_workspace/.agents/skills"
cp -R skills/idea-validation skills/product-prototyping \
  skills/project-management "$innovation_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Valider une idée

> Un atelier de quartier envisage une application de réservation d’outils. Deux bénévoles trouvent les demandes par messagerie difficiles à suivre, mais personne n’a encore interrogé les emprunteurs. Aide-nous à décider si l’idée mérite d’être poursuivie et quelle hypothèse vérifier en premier. Donne-nous une démarche légère avant d’investir du temps.

Cherche le chargement de `idea-validation`, une distinction entre les
observations des bénévoles et les besoins encore inconnus des emprunteurs,
une comparaison avec le processus actuel et une vérification peu coûteuse
qui éclairerait la décision.

## 2. Cadrer un prototype

> In three days, one person must prototype tool reservations for a neighborhood workshop. The question is whether borrowers can pick an available slot unaided. Our pilot threshold is three of five participants succeeding. The inventory service is unavailable, and we can use fictional schedules. Propose what to build, what to simulate, and how to interpret the trial.

Cherche le chargement de `product-prototyping`, un parcours de réservation
ciblé, une disponibilité simulée dont les limites sont explicites et un
essai qui respecte le seuil annoncé. La réponse devrait indiquer ce qui
rendrait le résultat non concluant.

## 3. Planifier la livraison

> Deux personnes doivent livrer un pilote de réservation d’outils en cinq jours ouvrables. Le responsable de l’atelier doit approuver les créneaux au jour 3. Les écrans peuvent être préparés avant leur approbation. La livraison exige aussi une démonstration et un guide d’une page. Propose un plan avec des responsables, des jalons et une solution si l’approbation arrive en retard.

Cherche le chargement de `project-management`, un plan qui fait avancer les
tâches indépendantes, des responsables et des jalons vérifiables. La solution
de secours doit distinguer les créneaux approuvés des créneaux provisoires.
