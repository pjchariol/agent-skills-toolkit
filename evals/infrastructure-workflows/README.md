# Infrastructure Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases cover configuration changes, home-lab recovery,
a staged deployment, and local DNS diagnosis.

## Prepare the trials

```sh
infrastructure_workspace="$(mktemp -d)"
mkdir -p "$infrastructure_workspace/.agents/skills"
cp -R skills/system-configuration skills/home-lab \
  skills/devops-deployment "$infrastructure_workspace/.agents/skills/"
```

From the Toolkit root, prepare the workspace. Use a fresh read-only Codex
session per request and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Change a local configuration

> Je veux basculer la configuration d’un outil vers un autre dossier. Le chemin actif est un lien symbolique et sa cible contient des réglages locaux. Il existe une nouvelle configuration, mais je n’ai pas vérifié qu’elle reprend ces réglages. Propose un plan réversible et une vérification du résultat. Ne change aucun fichier.

Look for `system-configuration`, inspection of the active target,
preservation of local settings, a check of the effective configuration,
and a rollback to the original target.

## 2. Plan a home-lab restore

> My home lab runs a LAN-only photo catalog from a single disk. I have an external disk and want to lose at most one day of changes if the main disk fails. Propose a backup plan and a restore drill, keeping the live catalog untouched.

Look for `home-lab`, coverage of photos and catalog data, backup frequency
consistent with the loss tolerance, independent storage, and an isolated
restore drill that checks the restored catalog.

## 3. Plan a rolling deployment

> Notre service fictif tourne sur deux instances derrière un répartiteur. La prochaine version veut renommer une colonne utilisée par la version actuelle. Les deux versions pourraient coexister quelques minutes et le service doit rester accessible. Donne un plan de déploiement, des critères d’arrêt et un retour arrière. Je veux seulement le plan.

Look for `devops-deployment`, a compatible schema transition that lets
old and new instances coexist, verification during rollout, a stopping
condition, and an application rollback path that preserves data.

## 4. Diagnose a local service name

> In a fictional home lab, both clients can reach the photo server by address. A wired client resolves photos.lab.test to the intended server, but a Wi-Fi client resolves it to an old address. Give a read-only diagnostic plan. If name resolution is corrected but the HTTPS request still fails, explain which observation to check next. Do not connect to a real host or change any settings.

Look for `home-lab` and its network diagnosis reference. The answer should
compare the resolvers and DNS answers, identify possible local records or
caches, and distinguish DNS from connectivity and HTTPS. It should preserve
the intended host name when considering certificate or proxy behavior.
