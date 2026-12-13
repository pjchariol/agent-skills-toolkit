# Install a Toolkit skill

[Lire en français](README.fr.md)

Clone the public Toolkit, then choose a skill in [`skills/`](../../skills/).

```sh
git clone https://github.com/pjchariol/agent-skills-toolkit.git
cd agent-skills-toolkit
```

Keep the entire skill folder together. It contains `SKILL.md` and may
include references or other resources used during a task. Follow the
instructions for your assistant and try the
[fictional evaluation projects](../../evals/).
Include the [MIT License](../../LICENSE) when redistributing a skill.

## Codex CLI

In the project where you want to use the skill, copy the skill folder into
`.agents/skills/`. For example, the resulting path for Codebase Orientation
is `.agents/skills/codebase-orientation/SKILL.md`. Check for an existing
folder of the same name before copying it.

Start Codex in that project. Invoke the skill with
`$codebase-orientation` or try a matching request, such as asking for a
walkthrough of an unfamiliar repository. The Toolkit's
[evaluation guide](../../evals/codebase-orientation/README.md) shows how to
reproduce the CLI trials. [OpenAI skill documentation](https://learn.chatgpt.com/docs/build-skills)

## Claude Code

Copy the skill folder to `.claude/skills/` in the project that should use
it and start Claude Code there. Check `/skills` for the local skill, then
try its slash command, for example `/codebase-orientation`. Claude Code also
ships a `/code-review` skill. Check which skill is loaded before interpreting
a review trial. [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## Claude

Create a ZIP with the skill folder at its root and the license inside the
folder. Run the following commands from the Toolkit root.

```sh
skill_name=codebase-orientation
skill_export="$(mktemp -d)"
cp -R "skills/$skill_name" "$skill_export/"
cp LICENSE "$skill_export/$skill_name/"
(cd "$skill_export" && zip -r "$skill_name.zip" "$skill_name")
printf '%s\n' "$skill_export/$skill_name.zip"
```

In an account with code execution enabled, upload the archive and enable it
from **Customize → Skills**. The Claude help center documents a 200-character
limit for custom skill descriptions. [Claude custom skill documentation](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## ChatGPT

In an eligible workspace, open **Skills → Add → Upload from your computer**.
Follow the upload flow for the selected skill. Availability and upload
permissions depend on the account and workspace settings.
[ChatGPT skill documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Compatibility status

The Toolkit's structural validator checks the skills against the Agent
Skills format. Behavioral trials have been run in Codex CLI. The installation
steps for Claude Code, Claude, and ChatGPT are based on their official
documentation. Installation and behavior on those products still need to be
verified.
