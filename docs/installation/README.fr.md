# Installer une skill du Toolkit

[Read in English](README.md)

Clone le Toolkit public, puis choisis une skill dans [`skills/`](../../skills/).

```sh
git clone https://github.com/pjchariol/agent-skills-toolkit.git
cd agent-skills-toolkit
```

Garde le dossier complet. Il contient `SKILL.md` et peut inclure des références
ou d’autres ressources utilisées pendant une tâche. Suis les instructions
pour ton assistant et fais un essai avec les [projets fictifs](../../evals/).
Inclus la [licence MIT](../../LICENSE) lorsque tu redistribues une skill.

## Codex CLI

Dans le projet où tu veux utiliser la skill, copie son dossier dans
`.agents/skills/`. Pour Codebase Orientation, le chemin obtenu est
`.agents/skills/codebase-orientation/SKILL.md`. Vérifie si un dossier porte
déjà ce nom avant de le copier.

Démarre Codex dans ce projet. Invoque la skill avec `$codebase-orientation` ou
soumets une demande adaptée, par exemple une présentation d’un dépôt que tu
découvres. Le [guide d’évaluation](../../evals/codebase-orientation/README.fr.md)
explique comment reproduire les essais dans la CLI.
[Documentation OpenAI sur les skills](https://learn.chatgpt.com/docs/build-skills)

## Claude Code

Copie le dossier de la skill dans `.claude/skills/` du projet qui doit
l’utiliser, puis démarre Claude Code dans ce projet. Vérifie que la skill
locale apparaît dans `/skills`, puis essaie sa commande, par exemple
`/codebase-orientation`. Claude Code fournit aussi une skill `/code-review`.
Vérifie laquelle est chargée avant d’interpréter un essai de relecture.
[Documentation Claude Code sur les skills](https://code.claude.com/docs/en/skills)

## Claude

Crée une archive ZIP avec le dossier de la skill à sa racine et la licence
à l’intérieur du dossier. Exécute les commandes suivantes depuis la racine
du Toolkit.

```sh
skill_name=codebase-orientation
skill_export="$(mktemp -d)"
cp -R "skills/$skill_name" "$skill_export/"
cp LICENSE "$skill_export/$skill_name/"
(cd "$skill_export" && zip -r "$skill_name.zip" "$skill_name")
printf '%s\n' "$skill_export/$skill_name.zip"
```

Dans un compte où l’exécution du code est activée, téléverse l’archive et
active la skill dans **Customize → Skills**. L’aide de Claude indique une
limite de 200 caractères pour les descriptions des skills personnalisées.
[Documentation Claude sur les skills personnalisées](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## ChatGPT

Dans un espace de travail admissible, ouvre **Skills → Add → Upload from your
computer**. Suis les étapes de téléversement pour la skill choisie. La
disponibilité et les permissions de téléversement dépendent du compte et des
réglages de l’espace.
[Documentation ChatGPT sur les skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## État de compatibilité

Le validateur du Toolkit vérifie la structure des skills selon le
format Agent Skills. Les essais de comportement ont été réalisés dans Codex
CLI. Les étapes pour Claude Code, Claude et ChatGPT s’appuient sur leur
documentation officielle. Leur installation et leur comportement restent à
vérifier sur ces trois produits.
