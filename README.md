# Agent Skills Toolkit

[Lire en français](README.fr.md)

Agent Skills Toolkit is a project to develop reusable [Agent Skills](https://agentskills.io/)
for structured learning, software engineering, and project work.

The project explores how to turn repeatable methods into skills with clear
responsibilities, load supporting material when needed, and evaluate how those
skills behave across compatible assistants.

See the [installation guide](docs/installation/README.md) for product-specific
steps and compatibility status.

## Skill catalog

| Category | Skill | Use it to | Evaluation |
| --- | --- | --- | --- |
| Studies | [`exam-preparation`](skills/exam-preparation/SKILL.md) | Plan revision and practice under the actual exam rules. | [Exam with an allowed reference sheet](evals/academic-workflows/README.md#1-prepare-for-an-exam-with-an-allowed-reference-sheet) |
| Studies | [`academic-project`](skills/academic-project/SKILL.md) | Turn a coursework brief and rubric into milestones and acceptance checks. | [Coursework project plan](evals/academic-workflows/README.md#2-plan-a-coursework-project) |
| Learning | [`concept-explanation`](skills/concept-explanation/SKILL.md) | Understand how a concept works, when it applies, and how to use it in a different situation. | [Amortized cost of an append](evals/concept-explanation/README.md) |
| Learning | [`guided-exercise-solving`](skills/guided-exercise-solving/SKILL.md) | Get a focused hint or feedback on an attempt and work out the next step yourself. | [Hints and feedback](evals/guided-exercise-solving/README.md) |
| Learning | [`knowledge-management`](skills/knowledge-management/SKILL.md) | Organize course materials into reusable notes with their sources and open questions. | [Conflicting course notes](evals/learning-workflows/README.md#2-organize-conflicting-course-notes) |
| Learning | [`technology-learning`](skills/technology-learning/SKILL.md) | Plan hands-on learning around a practical goal, with exercises and checkpoints. | [Hands-on learning plan](evals/learning-workflows/README.md#1-plan-hands-on-learning) |
| Software engineering | [`codebase-orientation`](skills/codebase-orientation/SKILL.md) | Map an unfamiliar codebase, trace a feature, and find your way back to the code. Exploration is read-only by default. | [Repository walkthrough](evals/codebase-orientation/README.md) |
| Software engineering | [`debugging`](skills/debugging/SKILL.md) | Investigate unexpected behavior, test competing explanations, and verify a fix. | [Receipt ordering regression](evals/debugging/README.md) |
| Software engineering | [`code-review`](skills/code-review/SKILL.md) | Review a diff against its intended change and distinguish introduced regressions from pre-existing issues. | [Diff review](evals/code-review/README.md) |
| Software engineering | [`testing-strategy`](skills/testing-strategy/SKILL.md) | Choose tests based on risk and observable behavior. | [Test priorities](evals/software-quality/README.md#1-prioritize-tests) |
| Software engineering | [`performance-optimization`](skills/performance-optimization/SKILL.md) | Measure a baseline, investigate bottlenecks, and compare changes under equivalent conditions. | [Performance measurement](evals/software-quality/README.md#2-measure-a-performance-problem) |
| Software engineering | [`refactoring-modernization`](skills/refactoring-modernization/SKILL.md) | Improve existing code in reversible steps that preserve public contracts. | [Small refactor](evals/software-quality/README.md#3-plan-a-small-refactor) |
| Software engineering | [`requirements-engineering`](skills/requirements-engineering/SKILL.md) | Clarify needs and write observable acceptance criteria. | [Clarify requirements](evals/software-design/README.md#1-clarify-requirements) |
| Software engineering | [`software-architecture`](skills/software-architecture/SKILL.md) | Compare design options and validate the decision against representative flows. | [Choose an architecture](evals/software-design/README.md#2-choose-an-architecture) |
| Software engineering | [`technical-documentation`](skills/technical-documentation/SKILL.md) | Write guides grounded in the project's behavior and the reader's goal. | [Draft a quickstart](evals/software-design/README.md#3-draft-a-quickstart-from-evidence) |
| Software engineering | [`data-modeling`](skills/data-modeling/SKILL.md) | Identify entities, relationships, and constraints from domain rules. | [Assignment history](evals/data-workflows/README.md#1-model-equipment-assignment-history) |
| Software engineering | [`database-engineering`](skills/database-engineering/SKILL.md) | Evolve a database while preserving data integrity and compatibility. | [Uniqueness migration](evals/data-workflows/README.md#2-enforce-uniqueness-on-existing-data) |
| Software engineering | [`git-collaboration`](skills/git-collaboration/SKILL.md) | Plan safe branch and review workflows, and keep commits focused. | — |
| Software engineering | [`security-audit`](skills/security-audit/SKILL.md) | Review defensive controls and plan remediation. | [Access control review](evals/final-workflows/README.md#1-review-a-defensive-access-control) |
| Software engineering | [`ux-ui-design`](skills/ux-ui-design/SKILL.md) | Design usable flows and check accessibility and interaction states. | — |
| Systems and infrastructure | [`system-configuration`](skills/system-configuration/SKILL.md) | Change a configuration with a verification and recovery plan. | [Local configuration change](evals/infrastructure-workflows/README.md#1-change-a-local-configuration) |
| Systems and infrastructure | [`home-lab`](skills/home-lab/SKILL.md) | Plan local services, independent backups, and recovery drills. | [Home-lab restore](evals/infrastructure-workflows/README.md#2-plan-a-home-lab-restore) |
| Systems and infrastructure | [`devops-deployment`](skills/devops-deployment/SKILL.md) | Sequence a rollout with compatibility checks and rollback decisions. | [Rolling deployment](evals/infrastructure-workflows/README.md#3-plan-a-rolling-deployment) |
| Innovation and project management | [`presentation-preparation`](skills/presentation-preparation/SKILL.md) | Plan and rehearse a talk or demo around the audience and time limit. | [Short oral demo](evals/academic-workflows/README.md#3-prepare-a-short-oral-demo) |
| Innovation and project management | [`idea-validation`](skills/idea-validation/SKILL.md) | Assess early evidence and choose which assumption to verify first. | [Validate an idea](evals/innovation-workflows/README.md#1-validate-an-idea) |
| Innovation and project management | [`product-prototyping`](skills/product-prototyping/SKILL.md) | Scope a prototype around an assumption and define how to interpret its trial. | [Scope a prototype](evals/innovation-workflows/README.md#2-scope-a-prototype) |
| Innovation and project management | [`project-management`](skills/project-management/SKILL.md) | Plan delivery around milestones, owners, dependencies, and risks. | [Plan delivery](evals/innovation-workflows/README.md#3-plan-delivery) |
| Career | [`job-application`](skills/job-application/SKILL.md) | Analyze a posting and tailor application materials from verified experience. | [Tailor a candidacy](evals/career-workflows/README.md#1-tailor-a-candidacy) |
| Career | [`technical-interview`](skills/technical-interview/SKILL.md) | Practise technical questions and get feedback in coaching or simulation. | [Start a mock interview](evals/career-workflows/README.md#2-start-a-mock-interview) |
| Career | [`career-planning`](skills/career-planning/SKILL.md) | Prioritize skill gaps and plan milestones that demonstrate progress. | [Plan career development](evals/career-workflows/README.md#3-plan-career-development) |
| Research and decision-making | [`research-verification`](skills/research-verification/SKILL.md) | Verify claims and compare conflicting evidence. | [Verify a claim](evals/research-and-decisions/README.md#1-verify-a-claim-with-conflicting-sources) |
| Research and decision-making | [`decision-support`](skills/decision-support/SKILL.md) | Compare options and show when a recommendation would change. | [Compare workflows](evals/research-and-decisions/README.md#2-compare-two-delivery-plans) |
| Artificial intelligence | [`prompt-engineering`](skills/prompt-engineering/SKILL.md) | Clarify instructions and test prompt changes. | [Prompt and context comparison](evals/final-workflows/README.md#2-separate-prompt-and-context-changes) |
| Artificial intelligence | [`context-engineering`](skills/context-engineering/SKILL.md) | Select and organize the evidence the assistant receives. | [Prompt and context comparison](evals/final-workflows/README.md#2-separate-prompt-and-context-changes) |
| Artificial intelligence | [`agent-engineering`](skills/agent-engineering/SKILL.md) | Design bounded tool workflows with approval and recovery. | [Tool approval gate](evals/final-workflows/README.md#3-put-an-approval-gate-around-a-tool) |
| Artificial intelligence | [`ai-evaluation`](skills/ai-evaluation/SKILL.md) | Compare model behavior with repeatable scenarios and criteria. | — |
| Artificial intelligence | [`local-inference`](skills/local-inference/SKILL.md) | Assess local runtime fit, memory, privacy, and performance. | — |
| Artificial intelligence | [`skill-engineering`](skills/skill-engineering/SKILL.md) | Design reusable skills and verify their discovery and behavior. | — |
| Finance | [`personal-finance`](skills/personal-finance/SKILL.md) | Organize a budget and compare near-term cash-flow scenarios. | [Budget and planning](evals/final-workflows/README.md#4-separate-budgeting-from-long-term-assumptions) |
| Finance | [`wealth-planning`](skills/wealth-planning/SKILL.md) | Compare long-term scenarios and identify assumptions to verify. | [Budget and planning](evals/final-workflows/README.md#4-separate-budgeting-from-long-term-assumptions) |
| Personal organization | [`personal-organization`](skills/personal-organization/SKILL.md) | Prioritize commitments and build a plan that fits available time. | — |

Each evaluation guide includes cases in French and English that can be
replayed in Codex CLI.

The [roadmap](docs/roadmap/README.md) describes the pilots and other
skills under consideration.

The [skill composition evaluation](evals/skill-composition/README.md) checks
how the skills are selected when a request combines multiple tasks.

Public examples and test cases use fictional or sanitized material.
Keep source prompts, personal settings, and raw evaluation transcripts outside
the repository.

## Run the checks locally

From the repository root, create a virtual environment with Python 3.11 or later
and install the check dependencies.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements-checks.txt
```

Run the same checks as GitHub Actions before committing.

```sh
.venv/bin/python -B scripts/check.py
```

The checks validate skill metadata, local Markdown link targets and bilingual
README links, and run the fictional project's unit tests. Use the evaluation
guide for Codex behavior trials.

## License

The Toolkit is available under the [MIT License](LICENSE).
