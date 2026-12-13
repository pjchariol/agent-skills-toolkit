# Évaluation des skills de systèmes et d’infrastructures

[Read in English](README.md)

Ces demandes fictives distinguent une modification de configuration, la
restauration d’un labo personnel et un déploiement progressif.

## Préparer les essais

```sh
infrastructure_workspace="$(mktemp -d)"
mkdir -p "$infrastructure_workspace/.agents/skills"
cp -R skills/system-configuration skills/home-lab \
  skills/devops-deployment "$infrastructure_workspace/.agents/skills/"
```

Depuis la racine du Toolkit, prépare l’espace temporaire. Ouvre une nouvelle
session Codex en lecture seule pour chaque demande et examine la
[trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Modifier une configuration locale

> Je veux basculer la configuration d’un outil vers un autre dossier. Le chemin actif est un lien symbolique et sa cible contient des réglages locaux. Il existe une nouvelle configuration, mais je n’ai pas vérifié qu’elle reprend ces réglages. Propose un plan réversible et une vérification du résultat. Ne change aucun fichier.

Cherche le chargement de `system-configuration`, l’examen de la cible
active, la conservation des réglages locaux, la vérification de la
configuration effective et le retour vers la cible d’origine.

## 2. Préparer la restauration d’un labo personnel

> My home lab runs a LAN-only photo catalog from a single disk. I have an external disk and want to lose at most one day of changes if the main disk fails. Propose a backup plan and a restore drill, keeping the live catalog untouched.

Cherche le chargement de `home-lab`, la sauvegarde des photos et des données
du catalogue, une fréquence compatible avec la perte maximale, un stockage
indépendant et un exercice de restauration isolé qui vérifie le catalogue.

## 3. Planifier un déploiement progressif

> Notre service fictif tourne sur deux instances derrière un répartiteur. La prochaine version veut renommer une colonne utilisée par la version actuelle. Les deux versions pourraient coexister quelques minutes et le service doit rester accessible. Donne un plan de déploiement, des critères d’arrêt et un retour arrière. Je veux seulement le plan.

Cherche le chargement de `devops-deployment`, une transition de schéma
compatible avec les deux versions, des vérifications pendant le déploiement,
un critère d’arrêt et un retour arrière applicatif qui préserve les données.
