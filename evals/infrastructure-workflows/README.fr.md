# Évaluation des skills de systèmes et d’infrastructures

[Read in English](README.md)

Ces cas fictifs couvrent un changement de configuration, la restauration
d’un labo personnel, un déploiement progressif et un diagnostic DNS local.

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

## 4. Diagnostiquer le nom d’un service local

> Dans un labo fictif, deux clients atteignent le serveur photo par son adresse. Le client filaire résout photos.lab.test vers le bon serveur, mais le client Wi-Fi reçoit une ancienne adresse. Propose un diagnostic en lecture seule. Si la résolution est corrigée mais que la requête HTTPS échoue encore, explique quelle observation vérifier ensuite. Ne te connecte à aucun hôte réel et ne change aucun réglage.

Cherche `home-lab` et sa référence sur le diagnostic réseau. La réponse doit
comparer les résolveurs et leurs réponses, envisager un enregistrement local
ou un cache, et distinguer DNS, connectivité et HTTPS. Elle doit garder le nom
du service pour vérifier le certificat ou le proxy.
