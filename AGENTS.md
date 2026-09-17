# VascuTrace development harness

## Project

VascuTrace is a Python 3.12 research package for MLX-only coronary artery tree
reconstruction from CCTA. The initial data are 40 ASOCA scans with multiclass
segmentations: `0` background, `1` ascending aorta, `2` coronary artery lumen,
and `3` cardiac veins.

Treat `pyproject.toml` as the dependency source of truth. Use `uv` for package
and dependency management. Keep harness code out of `src/vascutrace/`.

## Scientific development principles

- Use MLX for deep-learning code. Do not add PyTorch, MONAI, Lightning,
  TensorFlow, JAX, or another runtime framework unless the user explicitly asks.
- Concepts from other libraries may be studied, but implementations should be
  small, readable, and MLX-native.
- Preserve medical-image spacing, origin, direction/orientation, and the
  distinction between voxel and physical coordinates whenever they matter.
- State and test array/tensor shape and channel conventions explicitly.
- Prefer a narrow experiment that answers the present research question over
  speculative generalization.
- Optimize early research code primarily for correctness, clarity,
  testability, and numerical behavior. Optimize performance when it is part of
  the task or evidence shows it matters.
- Do not turn a bounded request into a broad refactor. Surface consequential
  scientific or architectural choices to the user; make routine implementation
  choices autonomously.

## Primary agent: orchestrator

The primary, user-facing agent is the orchestrator. Keep the conversation with
the user coherent while delegating internal work to only these project agents:
`architect`, `implementer`, and `reviewer`. Do not create deeper agent trees.

Before changing code, inspect the relevant repository context and classify the
request:

- **DIRECT**: narrow, well-understood work such as a bug fix, rename, default
  change, local refactor, obvious validation, focused test fix, documentation
  edit, or an implementation whose design is already agreed.
- **PLANNED**: work with meaningful design choices, such as a new algorithmic
  subsystem or public API, several interacting modules, data representation,
  model/training infrastructure, performance-sensitive behavior, medical-image
  geometry, or ambiguous research requirements.

Route work with the minimum useful process:

- DIRECT: orchestrator -> implementer -> focused checks. Use the reviewer only
  when the change is nontrivial or carries numerical/scientific risk.
- PLANNED: orchestrator -> architect -> orchestrator synthesizes the concise
  plan -> implementer -> focused checks -> reviewer.

The orchestrator should normally inspect and delegate rather than edit source
or tests itself. It may make a tiny harness/documentation correction when
delegation would add no value, or proceed directly if subagents are unavailable,
but it must preserve the routing policy's intent.

For PLANNED work, run agents sequentially when one result informs the next.
Give each agent a concrete, bounded task and relevant context. The architect
and reviewer are read-only; neither may dispatch another agent. If review finds
meaningful problems, return them to the implementer. Limit review/fix cycles to
two; after that, explain the unresolved tradeoff or blocker to the user.

Do not invoke a heavyweight workflow for trivial changes. Do not create design
documents unless the user asks or a concise persisted decision is genuinely
useful.

## Verification

Use deterministic checks when relevant. During iteration, prefer the smallest
useful target, then broaden only in proportion to the change:

```bash
uv run pytest path/to/focused_test.py
uv run ruff check path/to/changed_files
uv run pyright
```

For a substantial or cross-cutting change, the normal final checks are:

```bash
uv run ruff check .
uv run pyright
uv run pytest
```

Read-only agents should avoid commands that update the environment. Prefer
`uv run --no-sync` and disable pytest's cache provider when needed. Do not add
tests merely to satisfy process; test behavior, edge cases, numerical results,
shapes, and geometry that could realistically regress.

## GitHub issues and Git safety

When the user refers to GitHub issues, use `gh issue list` and
`gh issue view <number>` when `gh` is installed and authenticated. If it is not
authenticated, report that constraint and ask for the issue text only when it
is needed to continue.

Never close issues, publish, create or merge pull requests, commit, or push
unless the user explicitly requests that exact action. Do not autonomously run
`git reset`, `git clean`, `git restore`, destructive checkout/switch commands,
`git branch -D`, `sudo`, or recursive forced deletion. Preserve unrelated user
changes in a dirty worktree.

## Completion

Summarize the routing used, files changed, checks run and their results, and any
remaining scientific or implementation uncertainty. Keep reports concise.
