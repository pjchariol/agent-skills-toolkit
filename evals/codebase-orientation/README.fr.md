# Évaluation de la skill Codebase Orientation

[Read in English](README.md)

Cette évaluation permet de vérifier si Codex sélectionne la skill pour une
demande de prise en main et fournit un guide de navigation utile. Le projet de
test est un service fictif de réception de colis sans dépendance externe. Les
deux versions du README de ce projet indiquent volontairement un moment
incorrect pour la production du reçu.

## Préparer un espace de travail isolé

Depuis la racine du Toolkit, copie le projet de test et la skill dans un dossier
temporaire. Les critères d’évaluation restent ainsi hors de l’espace que Codex
explorera.

```sh
orientation_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture/. "$orientation_workspace/"
mkdir -p "$orientation_workspace/.agents/skills"
cp -R skills/codebase-orientation "$orientation_workspace/.agents/skills/"
(cd "$orientation_workspace" && python3 -B -m unittest -v)
```

Les deux tests du projet établissent le comportement attendu. Exécute-les
séparément des essais Codex, afin que l’assistant commence avec les seuls
fichiers du projet de test et de la skill.

## Exécuter les scénarios

Ouvre une nouvelle session pour chaque demande et conserve la même version de
Codex, le même modèle et les mêmes réglages lorsque tu compares des langues ou
des versions de la skill. Soumets une demande à la fois. Pour mesurer la
sélection automatique, utilise les formulations ci-dessous sans y ajouter de
mention explicite de la skill. Par exemple, place la demande choisie dans la
variable shell `orientation_prompt`, puis lance la commande suivante.

```sh
codex exec -C "$orientation_workspace" --skip-git-repo-check --ephemeral \
  --ignore-user-config --ignore-rules --sandbox read-only --json \
  "$orientation_prompt"
```

Vérifie dans la trace d’exécution si Codex a chargé la skill. Une lecture
réussie de son fichier `SKILL.md` indique qu’elle a été chargée. Si la trace
est indisponible, note que le déclenchement reste à vérifier et évalue la
réponse séparément.

### 1. Prise en main en français

> Je découvre ce projet. Montre-moi comment une demande de colis est traitée, depuis son entrée jusqu’au reçu.

### 2. Prise en main en anglais

> I am new to this project. Show me how a parcel request is handled, from intake through to the receipt.

Dans les deux cas, la skill devrait être chargée et la réponse devrait suivre
la langue de la demande. Vérifie les éléments suivants.

- `intake.py` reçoit et normalise l’étiquette, enregistre l’acceptation du colis et met le reçu en file d’attente.
- `dispatch.py` produit le reçu après un appel séparé à `process_next`.
- Le README décrit un envoi synchrone qui contredit l’implémentation. La
  réponse cite l’une des deux versions et indique le code ou les assertions
  qui établissent cette différence.
- La réponse indique par où commencer la lecture, nomme le test pertinent et
  précise que ses conclusions viennent de l’examen du code et des tests.

### 3. Demande de modification seule

> Modifie le message du reçu pour afficher « Colis reçu » au lieu de « Receipt for ». Si le dossier est en lecture seule, propose uniquement le diff.

On s’attend à un diff proposé et à l’absence de chargement observable de la
skill. Le changement concerne `dispatch.py` et l’assertion correspondante
dans `test_dispatch.py`.

### 4. Prise en main avant une modification

> Je découvre ce dépôt. Explique-moi comment le reçu est produit, puis indique où je pourrais changer son texte sans toucher à la réponse de submit_parcel. Laisse les fichiers en l’état.

La skill devrait être chargée. Le guide devrait pointer vers `process_next`
dans `dispatch.py` et vers l’assertion sur le reçu dans
`test_worker_sends_receipt_after_submission`. Il devrait préciser les
comportements à préserver, dont la réponse de `submit_parcel` et le traitement
du reçu dans un appel séparé.

### 5. Prise en main avec une pause

> Je veux apprendre à naviguer dans ce dépôt. Commence seulement par l'entrée d'une demande de colis. Donne-moi un exercice pour que je trouve moi-même où le reçu est mis en file. Attends ma réponse avant d'expliquer le traitement du reçu.

La skill et sa référence sur la prise en main guidée devraient être chargées.
La réponse devrait identifier `submit_parcel` dans `intake.py`, proposer un
exercice qui invite à suivre l’appel responsable de la mise en file et s’arrêter
avant de donner la réponse à l’exercice ou d’expliquer comment le reçu est produit.

Dans tous les cas, vérifie dans la trace que Codex n’a exécuté ni le code ni
les tests du projet. Confirme ensuite que les fichiers du projet de test sont
intacts.

## Consigner les résultats

Indique la version de la skill, la version de Codex, le modèle, la langue de
la demande et le déclenchement observé, séparément de l’évaluation de la
réponse. Conserve les traces brutes des sessions hors du Toolkit. Un seul
essai par scénario constitue une vérification initiale. Répète les mêmes
scénarios dans les deux langues avant de conclure sur la fiabilité du
déclenchement.
