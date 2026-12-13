# Toolkit roadmap

[Lire en français](README.fr.md)

The [skill catalog](../../README.md#skill-catalog) shows the skills available
today. This roadmap lists proposals. Names and priorities may change as the
workflows and evaluation cases become clearer.

## Learning pilots

[`guided-exercise-solving`](../../skills/guided-exercise-solving/SKILL.md)
helps learners make progress through hints and feedback. Its
[evaluation](../../evals/guided-exercise-solving/README.md) checks whether the
assistant identifies a useful next step while leaving the solution to the
learner.

[`concept-explanation`](../../skills/concept-explanation/SKILL.md) helps
learners connect an idea to its mechanism and conditions. Its
[evaluation](../../evals/concept-explanation/README.md) checks whether the
assistant explains an amortized bound and asks a useful transfer question.

[`technology-learning`](../../skills/technology-learning/SKILL.md) plans
practice toward a concrete goal. [`knowledge-management`](../../skills/knowledge-management/SKILL.md)
organizes existing materials and keeps their sources visible. The
[shared evaluation](../../evals/learning-workflows/README.md) checks whether
the assistant selects the workflow that matches each request.

## Academic and presentation pilots

[`exam-preparation`](../../skills/exam-preparation/SKILL.md) plans revision
within exam rules. [`academic-project`](../../skills/academic-project/SKILL.md)
turns a coursework brief into verifiable milestones.
[`presentation-preparation`](../../skills/presentation-preparation/SKILL.md)
plans an oral presentation around its audience and timing. The
[shared evaluation](../../evals/academic-workflows/README.md) checks the
distinct outcome of each workflow.

## Software quality pilots

[`testing-strategy`](../../skills/testing-strategy/SKILL.md) prioritizes
behavior checks by risk. [`performance-optimization`](../../skills/performance-optimization/SKILL.md)
guides comparable measurements. [`refactoring-modernization`](../../skills/refactoring-modernization/SKILL.md)
helps evolve existing code while preserving its contracts. The
[shared evaluation](../../evals/software-quality/README.md) checks these
three outcomes in separate requests.

## Software design pilots

[`requirements-engineering`](../../skills/requirements-engineering/SKILL.md)
makes needs testable. [`software-architecture`](../../skills/software-architecture/SKILL.md)
compares designs against those needs.
[`technical-documentation`](../../skills/technical-documentation/SKILL.md)
describes the system using the available evidence. The
[shared evaluation](../../evals/software-design/README.md) checks how each
skill handles a distinct request.

## Innovation and project management pilots

[`idea-validation`](../../skills/idea-validation/SKILL.md) examines the
case for pursuing an idea.
[`product-prototyping`](../../skills/product-prototyping/SKILL.md) turns an
assumption into a scoped experiment.
[`project-management`](../../skills/project-management/SKILL.md) organizes
delivery around commitments and dependencies. The
[shared evaluation](../../evals/innovation-workflows/README.md) compares
those tasks on the same fictional project.

## Career pilots

[`job-application`](../../skills/job-application/SKILL.md) fits an
application to the role using evidence.
[`technical-interview`](../../skills/technical-interview/SKILL.md) prepares
targeted practice and mock interviews.
[`career-planning`](../../skills/career-planning/SKILL.md) turns skill gaps
into demonstrable milestones. The
[shared evaluation](../../evals/career-workflows/README.md) covers the three
workflows with fictional profiles.

## Research and decision pilots

[`research-verification`](../../skills/research-verification/SKILL.md) traces
claims to evidence and examines disagreements.
[`decision-support`](../../skills/decision-support/SKILL.md) compares choices
and identifies when the recommendation would change. Their
[shared evaluation](../../evals/research-and-decisions/README.md) tests the
two workflows with fictional cases.

## Infrastructure pilots

[`system-configuration`](../../skills/system-configuration/SKILL.md)
plans a reversible configuration change.
[`home-lab`](../../skills/home-lab/SKILL.md) covers local services and
recoverability. [`devops-deployment`](../../skills/devops-deployment/SKILL.md)
plans compatible application rollouts. Their
[shared evaluation](../../evals/infrastructure-workflows/README.md)
uses fictional environments to check each workflow.

## Data pilots

[`data-modeling`](../../skills/data-modeling/SKILL.md) represents domain
rules and historical relationships.
[`database-engineering`](../../skills/database-engineering/SKILL.md) plans
compatible changes to databases with existing data. Their
[shared evaluation](../../evals/data-workflows/README.md) checks both workflows.

## Expanded catalog

The catalog now includes Git collaboration, defensive security, interface
design, AI workflows, financial planning, and personal organization. The
[selected evaluation](../../evals/final-workflows/README.md) covers access
controls, prompt and context boundaries, tool approvals, and budgeting.

## Preparing the first release

The [readiness evaluation](../../evals/release-readiness/README.md) records
behavioral coverage and revisits two skills using real files from fictional
workspaces.

## Possible extensions

Network engineering is currently part of the home lab scope. AI fundamentals
can use concept explanation, while MCP integration and retrieval workflows
draw on agent engineering, context engineering, and AI evaluation.
Investment analysis is currently part of long-term financial scenarios.
Consider dedicated skills for these areas when a distinct trigger and
evaluation case justify them.

Take a candidate forward when it has a distinct trigger, a useful outcome,
and a representative example that can be evaluated with public or fictional
materials. Check for overlap with existing skills before deciding its scope.
