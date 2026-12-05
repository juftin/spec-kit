# Installation Guide

## Prerequisites

- **Linux/macOS** (or Windows; PowerShell scripts now supported without WSL)
- A [supported AI coding agent](integrations/index.md#choose-an-integration).
  See your integration's page for its installation requirements, or use
  [`none`](integrations/none.md) for agent-neutral scaffolding.
- [uv](https://docs.astral.sh/uv/) for package management (recommended) or [pipx](https://pipx.pypa.io/) for persistent installation
- [Python 3.11+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads) *(optional — required only when the git extension is enabled)*

## Installation

> [!IMPORTANT]
> This fork is distributed from [juftin/spec-kit](https://github.com/juftin/spec-kit).
> The PyPI package `specify-cli` tracks upstream `github/spec-kit` and does not
> install this fork. Use the Git install below or install global agent skills
> with `npx skills add juftin/spec-kit -g`.

### Install from Source — Persistent Installation (Recommended)

Install once and use everywhere. Replace `vX.Y.Z` with a release tag from [Releases](https://github.com/juftin/spec-kit/releases) — keep the leading `v` (for example, `v0.12.11`, not `0.12.11`):

> [!NOTE]
> The command below requires **[uv](https://docs.astral.sh/uv/)**. If you see `command not found: uv`, [install uv first](./install/uv.md).

```bash
uv tool install specify-cli --from git+https://github.com/juftin/spec-kit.git@vX.Y.Z
```

Then initialize a project:

```bash
specify init <PROJECT_NAME> --integration copilot
```

### Global Skills Without Project Initialization

```bash
npx skills add juftin/spec-kit -g
# Or, after installing this fork's CLI:
specify integration install claude --global
```

These routes install skills in your home directory. Project-local `specify init`
keeps lightweight `.specify/` state and agent files; bare mode omits helper
scripts, template copies, and workflow copies. Feature operations still create
specifications under `docs/specs/`.

### One-time Usage

Run directly without installing — see the [One-time usage (uvx)](install/one-time.md) guide.

### Alternative Package Managers

- **PyPI** — upstream only; use the Git URL above for this fork
- **pipx** — see the [pipx installation guide](install/pipx.md)
- **Enterprise / Air-Gapped** — see the [air-gapped installation guide](install/air-gapped.md)

### Specify Integration

Interactive terminals prompt you to choose a coding agent integration during initialization. Non-interactive sessions, such as CI or piped runs, default to GitHub Copilot unless you pass `--integration`.

You can proactively specify your coding agent integration during initialization:

```bash
specify init <project_name> --integration claude
specify init <project_name> --integration gemini
specify init <project_name> --integration copilot
specify init <project_name> --integration codebuddy
specify init <project_name> --integration pi
specify init <project_name> --integration omp
```

The README examples use GitHub Copilot's default skills mode. To use another
supported agent, replace `copilot` with its
[integration key](integrations/index.md). See
[Command Invocation](integrations/cli.md#command-invocation) for the
syntax used by each agent and mode.

### Clean Repository & Zero-Footprint Initialization

By default, `specify init` operates in **bare** (`--bare`) mode when `--script` is omitted:

```bash
specify init . --integration copilot
```

In default zero-footprint mode:

- No `.specify/scripts/` or `.specify/templates/` are copied to your project.
- Spec Kit commands resolve bundled templates in memory directly from the installed package (`specify template`, `specify feature`, `specify plan`, `specify tasks`).
- Lightweight `.specify/` metadata and agent files remain; specifications use `docs/specs/`.
- Pass `--scaffold` (or `--script sh|ps|py`) if you want to copy legacy helper scripts into `.specify/`.

### Local Development / Editable Installation

To install Spec Kit from a local source checkout:

```bash
git clone https://github.com/juftin/spec-kit.git
cd spec-kit
uv tool install --editable .
# or: pip install -e .
```

### Global Agent Skills

To install Spec Kit agent skills globally across all projects on your workstation without adding agent configuration files to individual repositories:

```bash
# Via npx skills (installs pre-rendered skills from skills/speckit-*):
npx skills add juftin/spec-kit -g

# Or via the specify CLI:
specify integration install claude --global
```

### Specify Script Type (Shell, PowerShell, or Python)

Automation scripts are available as Bash (`.sh`), PowerShell (`.ps1`), and Python (`.py`) variants.

Auto behavior:

- Windows default: `ps`
- Other OS default: `sh`
- Interactive scaffold mode: you will be prompted unless you pass `--script`; bare mode skips script selection

Force a specific script type:

```bash
specify init <project_name> --script sh
specify init <project_name> --script ps
specify init <project_name> --script py
```

#### Preparing for PowerShell 7

Windows PowerShell 5.1 remains supported for now. Its support will be deprecated
in the next point release; PowerShell 7 is not required yet. To prepare, install
[PowerShell 7 or later](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell-on-windows)
if `pwsh` is not available. On Windows, one option is:

```powershell
winget install --id Microsoft.PowerShell --source winget
```

Open a new shell and run `pwsh --version` to confirm the installation. Use
`pwsh` to run Spec Kit's PowerShell scripts, and update project or CI commands
that invoke them with `powershell.exe`. PowerShell 7 installs alongside Windows
PowerShell 5.1.

### CI and AI Agent Harnesses

For environments without a keyboard, or a PTY that cannot send arrow keys, pass
`--non-interactive` so initialization never waits on a picker:

```bash
specify init my-project --non-interactive --ignore-agent-tools
```

`--ignore-agent-tools` skips the agent executable check when the agent will run
elsewhere; omit it when you want that check. Non-interactive initialization
defaults to Copilot unless you select another integration explicitly.

For a non-empty directory, `--force` acknowledges the merge warning. Review the
[existing-project guide](how-to/existing-projects.md) and commit or back up local
changes before initializing:

```bash
specify init --here --force --non-interactive --integration claude
```

### Ignore Agent Tools Check

If you prefer to get the templates without checking for the right tools:

```bash
specify init <project_name> --integration claude --ignore-agent-tools
```

## Verification

After installation, run the following command as a local version/runtime check:

```bash
specify version
```

This confirms that the `specify` command is available and reporting the expected version. It does not prove whether that executable came from PyPI or GitHub.

**Stay current:** Run `specify self check` periodically to learn whether a newer release is available — it is read-only and never modifies your installation. When you are ready to upgrade, follow the [Upgrade Guide](./upgrade.md).

After initialization with GitHub Copilot's default skills mode, the following
skills should be available. Invoke them in your agent's chat, not in the terminal:

- `/speckit-specify` - Create specifications
- `/speckit-plan` - Generate implementation plans
- `/speckit-tasks` - Break down into actionable tasks
- `/speckit-implement` - Execute implementation tasks
- `/speckit-analyze` - Validate cross-artifact consistency
- `/speckit-clarify` - Identify and resolve ambiguities
- `/speckit-checklist` - Generate quality checklists
- `/speckit-constitution` - Create or update project principles
- `/speckit-converge` - Assess codebase against artifacts and append remaining tasks

Scripts are installed into a variant subdirectory matching the chosen script type:

- `.specify/scripts/bash/` — contains `.sh` scripts (default on Linux/macOS)
- `.specify/scripts/powershell/` — contains `.ps1` scripts (default on Windows)
- `.specify/scripts/python/` — contains `.py` scripts (chosen with `--script py`; also installs the platform shell fallback)

## Choose a Process

After initialization, launch your coding agent in the project directory and
follow the [SDD quickstart](quickstart.md),
[bug-fixing quickstart](guides/bugfix.md), or
[idea assessment quickstart](guides/assessment.md). These are independent entry
points. SDD is available immediately; the other guides show how to install their
bundled, opt-in extensions.

## Troubleshooting

### Enterprise / Air-Gapped Installation

If your environment blocks access to PyPI or GitHub, see the [Enterprise / Air-Gapped Installation](install/air-gapped.md) guide for step-by-step instructions on creating portable wheel bundles.

### Git Credential Manager on Linux

If you're having issues with Git authentication on Linux, see the [Air-Gapped Installation guide](install/air-gapped.md#git-credential-manager-on-linux) for Git Credential Manager setup instructions.

> Agent invocation examples on this page use GitHub Copilot's default skills syntax (`/speckit-*`). For other integrations and modes, see [Command invocation](integrations/cli.md#command-invocation).
