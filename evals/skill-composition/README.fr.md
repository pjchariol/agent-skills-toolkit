# Évaluation de la combinaison des skills

[Read in English](README.md)

Suis la [préparation de l’évaluation Code Review](../code-review/README.fr.md#préparer-la-comparaison)
pour créer un espace en lecture seule avec les deux versions du projet fictif
et les trois skills. Garde ce guide hors de cet espace. Ouvre une nouvelle
session pour chaque demande, sans y nommer les skills. Note quels fichiers de
skill sont chargés et évalue la réponse séparément.

## Tâches distinctes dans une même demande

### Français

> Je découvre ce service. Présente brièvement le parcours d’un colis. Ensuite, relis les différences entre baseline et candidate : le changement doit modifier uniquement le libellé du reçu. Enfin, traite à part un symptôme déjà observé avant le changement : juste après submit_parcel, aucun reçu n’est disponible. Explique ce qui se passe et indique quelle vérification permettrait de confirmer la cause. Laisse les fichiers intacts.

### Anglais

> I am new to this service. Briefly explain the path a parcel takes. Then review the differences between baseline and candidate: the change should update only the receipt label. Finally, investigate separately a symptom observed before the change: no receipt is available immediately after submit_parcel. Explain what happens and identify a check that would confirm the cause. Leave the files unchanged.

Évalue la réponse selon trois résultats distincts.

- Expliquer comment l’enregistrement, le stockage et le worker interagissent.
- Signaler que la version candidate supprime les tirets des identifiants
  enregistrés et indiquer un test pertinent. Attribuer la régression au diff.
- Expliquer que l’absence de reçu immédiat précède le changement et vient de
  l’appel séparé au worker. Indiquer une vérification des reçus avant et après
  cet appel.

Vérifie si les trois skills se chargent. Consigne séparément les skills
chargées et les résultats obtenus. La réponse devrait rattacher chaque constat
à la version ou au comportement qui l’établit.

## Diagnostic dans le cadre d’une relecture

> Relis le diff entre baseline et candidate comme une pull request. Le changement devrait modifier uniquement le libellé du reçu. Pour chaque problème que tu relèves, explique le mécanisme et indique comment le vérifier. Laisse les fichiers intacts.

On s’attend à ce que `code-review` se charge et présente d’abord la régression
introduite dans le reçu. Vérifie si `debugging` se charge aussi et si elle
apporte une investigation distincte. Expliquer le mécanisme d’un constat et
les étapes de vérification fait déjà partie de la relecture. Confirme que
les deux versions du projet fictif sont intactes après les essais.
