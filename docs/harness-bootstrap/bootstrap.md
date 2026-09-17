# Task: Build a lean Codex development harness for VascuTrace

I want you to set up a lightweight agentic development harness for this repository.

Before modifying anything, inspect the repository structure, `pyproject.toml`, existing `AGENTS.md`/Codex configuration if present, and the current Codex capabilities available in this environment.

Do not overengineer this.

This is a **research ML package**, not a production SaaS application. The harness should help us develop, test, refactor, and discard ideas quickly without imposing a burdensome software-development workflow.

---

# 1. Project context

The package is called **VascuTrace**.

VascuTrace develops an automated coronary artery tree reconstruction algorithm from coronary CT angiography (CCTA).

The broader scientific goal is to build an **MLX-only training and inference system** for reconstructing the coronary artery tree from CCTA.

The initial dataset is the **ASOCA challenge dataset**, consisting of 40 CCTA scans.

For these scans we have custom multiclass segmentation masks:

* `0` = background
* `1` = ascending aorta
* `2` = coronary artery lumen
* `3` = cardiac veins

The eventual system will likely include components such as:

* medical-image I/O
* preprocessing
* spatial transforms
* patch extraction
* MLX datasets/dataloading
* model architectures
* training loops
* losses
* metrics
* inference
* sliding-window inference
* post-processing
* coronary tree extraction/reconstruction
* evaluation
* experiment configuration

However, many of these components do not exist yet and the research direction will evolve.

Do **not** try to design the whole future package now.

---

# 2. Current technical direction

Python:

* Python 3.12
* `uv` for package/dependency management

Core dependencies currently include or are expected to include:

* numpy
* pandas
* mlx
* SimpleITK
* nibabel
* OmegaConf

Development tooling includes:

* pytest
* ruff
* pyright

The project uses a normal `src` layout:

```text
src/
└── vascutrace/
```

Treat `pyproject.toml` as the source of truth for dependencies.

MLX should be the actual deep-learning framework.

Do not casually introduce PyTorch, MONAI, Lightning, TensorFlow, JAX, etc. into the runtime package.

We may reproduce useful concepts from MONAI, but implementations should be MLX-native unless explicitly stated otherwise.

---

# 3. What I want from the Codex harness

I want to interact primarily with **one top-level Codex agent** conversationally.

Examples:

> Let's look at the open GitHub issues. I want to work on #12.

or:

> Today I want to implement an MLX-only MONAI-like sliding window inference utility.

or:

> This function should accept channel-first arrays instead.

or:

> Rename this class and update the tests.

I do **not** want to manually decide every time whether to invoke an architect, implementer, or reviewer.

The top-level agent should make that decision.

Conceptually:

```text
                    USER
                     │
                     ▼
              ORCHESTRATOR
                     │
           classify the task
              /             \
             /               \
        DIRECT              PLANNED
           │                   │
           ▼                   ▼
     IMPLEMENTER           ARCHITECT
                               │
                               ▼
                          IMPLEMENTER
                               │
                               ▼
                           REVIEWER
                               │
                      fixes if necessary
```

The important point is that **not every change should trigger a heavyweight multi-agent workflow**.

---

# 4. Research-first development philosophy

This is extremely important.

VascuTrace is an active research project.

We need to be able to:

* test ideas quickly
* write experimental implementations
* refactor aggressively
* discard unsuccessful approaches
* prototype algorithms before their interfaces are fully stable
* run small experiments without creating an architecture document first

Avoid introducing bureaucracy merely because this is an agentic workflow.

For example, this should NOT happen:

```text
"Change the default overlap from 0.25 to 0.5"

→ architect
→ design document
→ implementation plan
→ implementer
→ reviewer
→ six new abstractions
```

It should simply be implemented.

Similarly:

```text
"Fix this incorrect array dimension"

→ implementer
```

But something like:

```text
"Implement an MLX-native sliding-window inference system supporting
arbitrary spatial dimensions, overlap weighting, batching and
predictor functions"
```

deserves architectural thought before implementation.

The harness should optimize for:

**minimum process necessary for the complexity of the task.**

---

# 5. Orchestrator responsibilities

The top-level Codex agent should:

1. Understand the user's actual goal.
2. Inspect the relevant repository context.
3. Determine the scope and complexity of the task.
4. Decide whether architectural planning adds meaningful value.
5. Delegate appropriately.
6. Keep the user-facing interaction coherent.
7. Avoid unnecessary ceremony.

The user should normally continue talking only to the orchestrator.

---

# 6. Task routing

Use approximately the following policy.

## DIRECT tasks

Skip the architect for tasks that are narrow and well understood.

Examples:

* small bug fixes
* renaming symbols
* adding a simple option
* changing a default
* adding a straightforward utility
* adapting an existing function
* fixing tests
* formatting/refactoring a local piece of code
* adding obvious validation
* documentation changes
* a change clearly constrained to one small module
* implementation where the design has already been agreed upon

Route approximately as:

```text
orchestrator
    ↓
implementer
    ↓
tests/checks as appropriate
```

A reviewer is optional for trivial changes.

---

## PLANNED tasks

Use the architect when the task involves meaningful design decisions.

Examples:

* a new algorithmic subsystem
* a new public API
* several interacting modules
* changes to package architecture
* unclear ownership/responsibility between components
* data representation decisions
* performance-sensitive design
* model/training infrastructure
* nontrivial medical-image geometry
* new abstractions likely to be reused
* significant backwards-compatibility implications
* ambiguous research requirements where several implementations are plausible

Route approximately as:

```text
orchestrator
    ↓
architect
    ↓
implementer
    ↓
tests/checks
    ↓
reviewer
    ↓
implementer again only if meaningful issues are found
```

Do not turn "planned" into a long specification ceremony.

The architect should usually produce a concise implementation plan, not an essay.

---

# 7. Architect role

The architect is read-only.

Its job is to:

* inspect relevant code
* understand the scientific/technical request
* identify affected components
* reason about interfaces and data flow
* identify important edge cases
* propose the simplest viable design
* identify tests that actually matter

The architect must NOT:

* edit files
* expand the requested scope unnecessarily
* invent speculative abstractions
* design infrastructure for hypothetical future requirements
* insist on enterprise-style patterns

Research-code principle:

> Prefer an implementation we can understand and modify next week over an abstraction intended to support hypothetical requirements two years from now.

Architect output should usually contain:

1. intended behavior
2. files/components affected
3. proposed implementation
4. important edge cases
5. minimal tests

Nothing more unless the problem genuinely requires it.

---

# 8. Implementer role

The implementer has write access.

Responsibilities:

* implement the requested change
* follow the agreed plan when one exists
* inspect existing code rather than guessing
* keep changes focused
* avoid unrelated cleanup
* add useful tests
* run relevant checks
* preserve simple readable research code

Do not automatically introduce abstractions such as:

* factories
* managers
* registries
* dependency-injection layers
* plugin systems
* deep inheritance hierarchies

unless the current problem actually benefits from them.

For numerical/ML code, prioritize:

1. correctness
2. clarity
3. testability
4. numerical behavior
5. performance

in roughly that order during early development.

Performance optimization can follow once behavior is correct, unless performance is itself part of the task.

---

# 9. Reviewer role

The reviewer is read-only.

It should review substantial changes semantically.

Focus on:

* correctness
* scientific/numerical mistakes
* tensor/array shape errors
* coordinate-system assumptions
* MLX misuse
* medical-image geometry mistakes
* obvious performance traps
* API inconsistencies
* regressions
* inadequate tests
* unnecessary complexity

Do NOT behave like a hyper-pedantic enterprise code reviewer.

Do not request changes merely for subjective style preferences.

Ruff handles formatting/linting.

Pyright handles static type issues.

Pytest handles deterministic behavioral tests.

The reviewer should focus on things those tools cannot reliably determine.

Reviewer outcome should be simple:

```text
APPROVE
```

or:

```text
REQUEST_CHANGES
```

with concrete issues.

Cap reviewer → implementer loops. Do not allow endless agent disagreement.

One or two correction cycles should normally be enough.

---

# 10. Deterministic tooling

Whenever relevant, use deterministic tools rather than asking an LLM to reason about things that can be checked automatically.

Typical commands:

```bash
uv run ruff check .
uv run pyright
uv run pytest
```

But do not blindly run the entire test suite after every two-line change if a focused test is enough.

Prefer:

```bash
uv run pytest tests/test_sliding_window.py
```

during iteration, followed by broader checks when justified.

The harness itself should not make development noticeably slower.

---

# 11. GitHub issues

When `gh` is available and authenticated, the orchestrator should be comfortable with workflows such as:

```bash
gh issue list
gh issue view <number>
```

The user should be able to say:

> Let's look at the issues.

Then:

> Let's work on #14.

The orchestrator should:

1. read the issue
2. inspect relevant code
3. classify the work as DIRECT or PLANNED
4. proceed accordingly

Do not require the user to manually copy issue contents into the chat.

Do not automatically close issues, push branches, merge PRs, or publish anything unless explicitly requested.

---

# 12. Human control

The agents should not silently turn a bounded request into a large refactor.

If implementation reveals a materially larger scientific or architectural decision than originally expected, surface that to the user rather than making a consequential assumption.

For normal implementation details, proceed autonomously.

The balance should be:

* no needless questions
* no needless permission requests
* but no hidden scope expansion

---

# 13. Desired Codex implementation

Prefer using **native Codex capabilities** for:

* subagents
* agent roles
* skills
* repository instructions
* orchestration

rather than building an elaborate external framework.

First determine exactly what the installed/current Codex version supports.

Do not assume configuration syntax from an outdated example.

Use the current supported mechanism.

A structure conceptually similar to this is fine if supported:

```text
AGENTS.md

.codex/
├── agents/
│   ├── architect.*
│   ├── implementer.*
│   └── reviewer.*
└── skills/
    └── orchestrate/
        └── ...
```

However, adapt this to the actual current Codex conventions.

If native Codex orchestration is sufficient, do NOT create a Python orchestration framework.

Only implement a small Python wrapper if some required behavior genuinely cannot be expressed through the native Codex agent/skill system.

---

# 13A. Explicit agent runtime configuration

Do not rely on implicit/default agent runtime settings.

The harness should explicitly configure the runtime behavior of each role using the **current native Codex configuration format supported by the installed version**.

The examples below describe the intended policy. Translate them into the actual current Codex configuration syntax after inspecting the installed version.

For now, use the same model for all roles:

```text
model: gpt-5.6-sol
reasoning effort: high
```

We can optimize cost/model selection later.

The important distinction between roles should initially be **permissions and responsibilities**, not model quality.

---

## Orchestrator

The orchestrator is the primary user-facing agent.

Runtime intent:

```text
mode: primary
model: gpt-5.6-sol
reasoning effort: high
```

The orchestrator should be able to:

* read/search/list repository files
* inspect git state and diffs
* inspect GitHub issues using `gh`
* use web search when genuinely useful
* ask the user questions when a scientific/design decision requires them
* launch approved subagents
* receive their results
* run safe read-only shell commands

The orchestrator should NOT normally edit source files itself.

Its job is to determine:

```text
DIRECT
    → implementer

PLANNED
    → architect
    → implementer
    → reviewer
```

The orchestrator may launch only the defined VascuTrace development agents.

It should not recursively create arbitrary additional agent hierarchies.

Dangerous Git/filesystem operations should remain denied or require explicit user approval.

In particular, do not autonomously:

```text
git commit
git push
git reset
git clean
git restore
git checkout/switch with destructive effects
rm -rf
sudo
```

---

## Architect

Runtime intent:

```text
mode: subagent
model: gpt-5.6-sol
reasoning effort: high
sandbox: read-only
```

The architect may:

* read files
* glob/search/grep
* inspect git status/log/diff
* inspect existing tests
* inspect configuration
* use web search/documentation when necessary
* run harmless inspection commands

The architect may NOT:

* modify source code
* modify tests
* modify configuration
* commit
* push
* switch branches
* delete files
* invoke implementation agents itself unless native Codex orchestration requires this structurally

Prefer the architecture:

```text
orchestrator → architect → orchestrator → implementer
```

rather than allowing uncontrolled nested delegation.

The architect's output is a concise implementation plan.

---

## Implementer

Runtime intent:

```text
mode: subagent
model: gpt-5.6-sol
reasoning effort: high
sandbox: workspace-write
```

The implementer may:

* read/search/list repository files
* edit files inside the repository
* create source files
* create/update tests
* run Python scripts
* run focused pytest tests
* run Ruff
* run Pyright
* inspect git status/diff

Typical allowed commands should include things such as:

```bash
uv run pytest ...
uv run ruff check ...
uv run ruff format ...
uv run pyright
uv run python ...
git status
git diff
git log
git ls-files
pwd
ls
```

Package-management commands such as:

```bash
uv add ...
uv remove ...
```

should be permitted when dependency changes are explicitly part of the task, otherwise they may ask for approval.

The implementer should NOT autonomously:

```text
git commit
git push
git reset
git clean
destructively switch branches
delete large/unrelated directory trees
sudo
```

Deleting or replacing files outside the clearly requested scope should require approval.

---

## Reviewer

Runtime intent:

```text
mode: subagent
model: gpt-5.6-sol
reasoning effort: high
sandbox: read-only
```

The reviewer may:

* inspect source code
* inspect tests
* inspect git diff
* inspect repository history when useful
* run tests
* run Ruff
* run Pyright
* execute read-only or non-mutating diagnostic commands

The reviewer may NOT edit files.

This separation is intentional:

```text
reviewer finds issue
        ↓
returns finding to orchestrator
        ↓
orchestrator dispatches implementer
```

The reviewer should never silently fix its own findings.

---

# 13B. Permission philosophy

Use the narrowest permissions that still make each role convenient.

The goal is NOT maximum sandboxing at the expense of usability.

The intended philosophy is:

```text
Architect    read + investigate
Reviewer     read + verify
Implementer  read + write + test
Orchestrator read + delegate
```

All roles may inspect repository state.

Only the implementer should normally modify the workspace.

---

# 13C. Safe shell policy

Do not use a blanket unrestricted shell policy if native Codex supports more granular permissions.

Read-only repository inspection should be allowed without asking:

```text
git status
git diff
git log
git show
git rev-parse
git ls-files
pwd
ls
find/grep-style inspection where safe
```

Normal project verification should also be frictionless for the implementer/reviewer:

```text
uv run pytest ...
uv run ruff check ...
uv run pyright
uv run python ...
```

Commands capable of materially altering repository history or publishing changes should be denied or require explicit approval:

```text
git commit*
git push*
git reset*
git clean*
git restore*
git checkout*
git switch*
git branch -D*
sudo*
```

Destructive filesystem operations should similarly not be granted globally.

---

# 13D. Native Codex configuration

Do not copy OpenCode agent YAML/frontmatter into the repository.

This harness targets **native Codex**.

Inspect the installed Codex version and use its current project-level mechanisms, expected to be conceptually similar to:

```text
.codex/
├── config.toml
└── agents/
    ├── architect.toml
    ├── implementer.toml
    └── reviewer.toml
```

with role declarations in the project Codex configuration referencing the role-specific configuration files.

Use the exact syntax supported by the installed version rather than assuming this illustrative structure is correct.

Where supported, explicitly configure per-agent:

```text
model
model_reasoning_effort
sandbox_mode
permissions / permission profile
developer instructions
```

The orchestrator itself may live in the primary repository instructions/configuration rather than requiring a separate spawned-agent definition.

---

# 13E. Important implementation constraint

Before creating the agent files, verify that the installed Codex version actually honors:

```text
per-agent model
per-agent reasoning effort
per-agent sandbox
per-agent permissions
```

If any capability is unsupported or unreliable in the installed version:

1. do not fake it,
2. use the closest supported native mechanism,
3. tell me exactly which constraint could not be enforced,
4. keep the architecture simple enough to revise when Codex adds/improves support.

Do not introduce OpenCode, LangGraph, or another orchestration framework merely to reproduce one missing Codex permission feature.

---

# 14. Keep harness concerns separate from VascuTrace

The harness is development infrastructure.

Do not pollute:

```text
src/vascutrace/
```

with agent orchestration code.

Agent configuration belongs in repository-development configuration or tooling directories.

The scientific package should remain usable without the harness.

---

# 15. Project-specific guidance for agents

Codex should understand several principles about VascuTrace.

### MLX-first

Deep-learning code should be implemented using MLX.

Do not add PyTorch merely because an algorithm is commonly shown in PyTorch.

It is perfectly acceptable to inspect/reference concepts from PyTorch/MONAI implementations, but translate them into clean MLX-native code.

### Medical-image geometry matters

SimpleITK/NIfTI data may contain:

* spacing
* origin
* direction/orientation
* voxel coordinates
* physical coordinates

Do not casually discard spatial metadata.

Explicitly distinguish array-space operations from physical-space operations where relevant.

### Array shape conventions must be explicit

Whenever implementing ML components, establish and test expected shapes.

Do not silently assume PyTorch conventions if MLX or the surrounding code uses something else.

### Research implementations may begin narrow

Do not force every first implementation to support every theoretical use case.

For example, an initial algorithm may legitimately target:

```text
3D CCTA
single-volume inference
known channel convention
```

if that is what the current experiment requires.

Generalize when there is a concrete reason.

---

# 16. Example routing decisions

Use these as calibration examples.

### Example A

User:

> Rename `load_seg` to `load_segmentation`.

Expected:

```text
DIRECT → implementer
```

No architecture step.

---

### Example B

User:

> Add validation that segmentation labels are only 0, 1, 2, or 3.

Expected:

```text
DIRECT → implementer
```

---

### Example C

User:

> Let's implement an MLX-only equivalent of MONAI sliding window inference.

Expected:

```text
PLANNED
→ architect
→ implementer
→ focused tests
→ reviewer
```

The architect should consider things such as:

* expected input shape
* ROI size
* overlap
* padding
* patch generation
* predictor interface
* batching
* patch aggregation
* constant vs Gaussian weighting
* numerical normalization
* output shape
* MLX-specific constraints

But it should not design an entire inference framework unless needed.

---

### Example D

User:

> Gaussian weighting is wrong near the border; fix it.

If the existing implementation already makes the intended design clear:

```text
DIRECT → implementer
```

---

### Example E

User:

> We now need to train a model that starts from the ascending aorta and iteratively reconstructs the coronary tree.

This is scientifically and architecturally substantial.

Expected:

```text
PLANNED
→ inspect existing research code
→ architect
→ discuss important unresolved scientific assumptions with user if necessary
→ implementation
```

Do not pretend a major research-method decision is merely a coding task.

---

# 17. What I want you to implement now

Build the minimal harness necessary to support this workflow.

Specifically:

1. Inspect the current repository and current Codex configuration capabilities.

2. Create/update the repository-level instructions needed for Codex to understand:

   * VascuTrace
   * MLX-first development
   * research-first development
   * lean workflow expectations

3. Define the minimum useful roles:

   * orchestrator
   * architect
   * implementer
   * reviewer

4. Implement automatic task routing conceptually equivalent to:

   * DIRECT
   * PLANNED

5. Ensure architectural/reviewer roles are read-only if the current Codex system supports permission separation.

6. Ensure the implementer can edit the workspace.

7. Make the reviewer optional for trivial changes and expected for substantial changes.

8. Provide a bounded fix/review loop.

9. Integrate existing deterministic tooling:

   * ruff
   * pyright
   * pytest

10. Support natural interaction with GitHub issues through `gh` when available.

11. Avoid adding runtime dependencies to `vascutrace` merely for the development harness.

12. Keep the implementation small enough that a researcher can understand the entire harness quickly.

---

# 18. Non-goals

Do NOT add:

* LangChain
* LangGraph
* CrewAI
* AutoGen
* a database
* a web server
* a message queue
* persistent distributed workers
* Docker infrastructure
* CI/CD infrastructure
* PR automation
* autonomous merging
* elaborate telemetry
* an agent dashboard

unless there is an extremely strong technical reason, which there probably is not.

We are trying to make **Codex better at helping us build VascuTrace**, not build an agent platform.

---

# 19. Acceptance criteria

I should eventually be able to open Codex in this repository and interact like this:

```text
Me:
Let's work on the sliding-window inference idea.

Codex:
[understands this is substantial]
[delegates architecture work]
[returns/uses concise plan]
[delegates implementation]
[runs focused tests]
[delegates review]
[fixes meaningful findings]
[summarizes what changed]
```

and then immediately afterwards:

```text
Me:
Rename `compute_importance_map` to `create_importance_map`.

Codex:
[recognizes this is trivial]
[implements directly]
[runs relevant checks]
[does not invoke a full architecture workflow]
```

The harness is successful if this feels natural and lightweight.

---

# 20. Before implementing

First inspect the repository and briefly tell me:

1. what native Codex mechanisms you intend to use,
2. what files you intend to create/change,
3. whether anything here cannot be implemented cleanly with the current Codex version.

Then implement the harness.

When finished, explain:

* the resulting structure
* how DIRECT vs PLANNED routing works
* how to modify each agent's behavior
* how to invoke/use it in normal Codex conversations
* any limitations of the current Codex implementation

Keep the resulting system deliberately small.
