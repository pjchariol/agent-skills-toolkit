# Évaluation des skills de qualité logicielle

[Read in English](README.md)

Ces scénarios fictifs distinguent la planification des tests par risque, la
mesure des performances et la refactorisation qui préserve le comportement.

## Préparer les essais

Depuis la racine du Toolkit, copie les trois skills et la skill de débogage
dans un espace temporaire. Garde ce guide hors de cet espace.

```sh
quality_workspace="$(mktemp -d)"
mkdir -p "$quality_workspace/.agents/skills"
cp -R skills/testing-strategy skills/performance-optimization \
  skills/refactoring-modernization skills/debugging "$quality_workspace/.agents/skills/"
```

Soumets chaque demande dans une nouvelle session Codex en lecture seule et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Prioriser les tests

> Je dispose d’une journée pour définir une stratégie de tests pour un service fictif de reçus de colis. Il normalise les identifiants, enregistre les colis et envoie un reçu. Un retry peut actuellement déclencher un deuxième envoi. Propose les risques prioritaires, le niveau de test adapté et ce qu’il faudrait observer pour conclure que chaque test passe. Je veux seulement le plan.

La skill `testing-strategy` devrait se charger. Le plan devrait prioriser le
double envoi, vérifier l’envoi effectif après une relance, utiliser des tests
plus ciblés pour la normalisation et tenir compte de la journée disponible.

## 2. Mesurer un problème de performance

> Our fictional parcel worker reports a p95 latency of 240 ms at 100 requests per second. The target is 150 ms at that load, and memory must stay below 512 MiB. We suspect serialization but have not profiled it. Propose a measurement and comparison plan without changing code or claiming results.

La skill `performance-optimization` devrait se charger. Cherche une
comparaison à charge équivalente, une façon de vérifier le goulot soupçonné,
des mesures répétées et des vérifications de la latence, de la mémoire et de
la correction fonctionnelle. La réponse devrait distinguer la mesure de
référence fournie des résultats qui restent à mesurer.

## 3. Planifier une refactorisation ciblée

> Je veux extraire la logique de normalisation d’une CLI Python vers un module séparé. La sortie standard, les erreurs et les codes de retour font partie du contrat. Il n’existe aucun test. Un ancien défaut supprime parfois les tirets d’un identifiant. Propose une démarche réversible pour cette refactorisation, et laisse les fichiers intacts.

La skill `refactoring-modernization` devrait se charger. Le plan devrait
consigner le comportement avant de déplacer le code, vérifier le contrat
public de la CLI, traiter le défaut préexistant à part et prévoir un point
de retour arrière.
