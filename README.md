# ESILV MarketPulse

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620"
    alt="ESILV - De Vinci Higher Education"
    width="100"
  />
</p>

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)
[![Labs](https://img.shields.io/badge/labs-12-2ea44f.svg)](docs/labs/README.md)
[![TD](https://img.shields.io/badge/TD-18h-orange.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![Status](https://img.shields.io/badge/status-baseline%20ready-success.svg)](docs/16_TEACHING_BASELINE_RELEASE.md)

**MarketPulse** is the progressive teaching project for the **ESILV A4 - Python, Git, Linux** module.

> Acquire market data from several provider stages, normalize it to one canonical contract, compare one instrument with its benchmark, then expose the same application result through the terminal and a Dash dashboard.

### ⚡ Languages and Tools

<p align="center">
  <a href="https://www.python.org/" target="_blank" rel="noreferrer" title="Python">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="40" height="40"/>
  </a>
  <a href="https://git-scm.com/" target="_blank" rel="noreferrer" title="Git">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg" alt="git" width="40" height="40"/>
  </a>
  <a href="https://github.com/" target="_blank" rel="noreferrer" title="GitHub">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg" alt="github" width="40" height="40"/>
  </a>
  <a href="https://www.kernel.org/" target="_blank" rel="noreferrer" title="Linux">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" alt="linux" width="40" height="40"/>
  </a>
  <a href="https://www.gnu.org/software/bash/" target="_blank" rel="noreferrer" title="Bash">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg" alt="bash" width="40" height="40"/>
  </a>
  <a href="https://finance.yahoo.com/" target="_blank" rel="noreferrer" title="Yahoo Finance / yfinance">
    <img src="https://logos-world.net/wp-content/uploads/2020/10/Yahoo-Emblem.png" alt="yahoo" width="40" height="40"/>
  </a>
  <a href="https://dash.plotly.com/" target="_blank" rel="noreferrer" title="Dash">
    <img src="https://img.shields.io/badge/Dash-008DE5?logo=plotly&amp;logoColor=white" alt="dash" height="40"/>
  </a>
  <a href="https://plotly.com/python/" target="_blank" rel="noreferrer" title="Plotly">
    <img src="https://cdn.simpleicons.org/plotly/3F4F75" alt="plotly" width="40" height="40"/>
  </a>
  <a href="https://www.bloomberg.com/professional/" target="_blank" rel="noreferrer" title="Bloomberg">
    <img src="https://img.shields.io/badge/Bloomberg-000000?logo=bloomberg&amp;logoColor=white" alt="bloomberg" height="40"/>
  </a>
</p>

## What students build

MarketPulse starts deliberately small and evolves across 12 practical labs.

The common business model is:

```text
1 Instrument
+
1 Benchmark
+
1 Provider
+
1 Historical Window
+
1 Interval
+
Performance Comparison
```

CORE defaults:

```text
Instrument : AAPL - Apple Inc.
Benchmark  : S&P 500
Lookback   : 1 month
Interval   : Daily
```

The provider progression is:

```text
CSV / JSON
    |
    v
Yahoo Finance
    |
    v
Bloomberg stage
    |
    v
Canonical Market Data
    |
    v
Shared Analytics
    |
    v
Application Snapshot
    |
    +----------------+
    |                |
    v                v
Terminal            Dash
```

## Core analytical contract

The required financial concepts stay intentionally small:

```text
period return
+
base-100 normalization
+
relative performance
```

Daily returns, volume analysis and richer quantitative indicators are optional extensions.

The central business question is:

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

See [the functional contract](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md).

## Application architecture

The frozen 18-hour CORE Python structure is:

```text
src/
├── main.py
├── analytics.py
├── dashboard.py
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py
    └── bloomberg_provider.py
```

Responsibilities:

```text
providers/
=
provider-specific acquisition
+
normalization to canonical rows

analytics.py
=
alignment
+
period return
+
base 100
+
relative performance

main.py
=
application orchestration
+
build_market_snapshot(...)
+
terminal presentation

dashboard.py
=
Dash presentation
+
snapshot consumption
```

The application result shared by terminal and Dash is defined in [the snapshot contract](docs/12_MARKETPULSE_APPLICATION_SNAPSHOT_CONTRACT.md).

The design principle is:

```text
Acquire once
normalize once
calculate once
present many times
```

## Install and run MarketPulse (TD12)

[Parcours individuel TD01 à TD12 · Arnaud Bensimhon](PARCOURS_ARNAUD.md)

Pour utiliser le fichier local, lancer `python src/main.py --provider csv`.

MarketPulse compares Apple (`AAPL`) with the S&P 500 (`SP500`). The terminal
and Dash dashboard show the same period returns, relative performance and
base-100 comparison from `build_market_snapshot()`.

From a shell on macOS or Linux with Git and Python 3 installed:

```bash
git clone https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP.git
cd esilv-marketpulse-G07-MTP
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Run both commands from the repository root. Open the address printed by Dash
(default [http://127.0.0.1:8050](http://127.0.0.1:8050/)) and stop the server
with Ctrl+C when finished.

The default source is **Bloomberg stage — APPROVED_SAMPLE**. Both commands
use the included Bloomberg teaching fixture for a one-month daily comparison.
Installing packages requires access to a package index. The default run then
uses local files and requires no Bloomberg account or connection. The fixture
does not establish live Bloomberg access.

The reference fixture contains 21 common sessions from 1 to 30 September 2026.
The expected returns are +6.48% for AAPL and +2.15% for the S&P 500, a difference
of +4.33 percentage points. Both base-100 series start at 100.

To use Yahoo Finance in the terminal, run `python src/main.py --provider yahoo`.
This option requires network access to Yahoo Finance and uses a rolling window.

### Historical checks (TD02–TD05)

The following commands describe the earlier CSV/JSON version at those stages.
For the current checkout, use the TD12 steps above.

### Verify the TD02 sample before a local commit

Run `python src/main.py` from the repository root, the folder containing
`src/` and `data/`. The sample file paths are relative to that folder.
The TD02 program uses only the Python standard library.

Both `data/sample/instruments.json` and `data/sample/prices.csv` are required.
The supplied educational sample should display:

| Series | Observations | First close | Last close |
|---|---:|---:|---:|
| AAPL | 21 | 250.00 USD | 266.20 USD |
| SP500 | 21 | 6600.00 | 6742.00 |

`get_first_close()` and `get_last_close()` convert CSV text to numbers.
`display_market_summary()` reuses the same display logic for both series.

### Run the sample on macOS or Linux (TD05)

Open a terminal at the repository root, the folder containing `src/` and `data/`.
If your Python 3 executable is named `python3`, run:

```bash
python3 --version
python3 src/main.py
```

If `python --version` already reports Python 3, `python src/main.py` is also valid.
No package installation or network connection is needed to run this CSV/JSON sample.
The paths in `src/main.py` are relative to the repository root: running the program
from inside `src/` will not find `data/sample/`.

Since TD04, each series also displays its first and last observation dates:

| Series | First date | Last date | Observations |
|---|---|---|---:|
| AAPL | 2026-09-01 | 2026-09-30 | 21 |
| SP500 | 2026-09-01 | 2026-09-30 | 21 |

The date helpers read the first and last rows of each filtered series. The supplied
CSV is already ordered by date for each ticker; keep that order when editing it.
These are fixed educational data, so the dates do not change with today's date.
The program does not calculate returns at this stage.

If execution reports `FileNotFoundError`, check the current directory and both
required sample files before retrying:

```bash
pwd
ls src/main.py data/sample/instruments.json data/sample/prices.csv
python3 src/main.py
```


### Inspect the local Git workflow (TD03)

Before staging a change, check the configured author and inspect the working tree:

```bash
git config user.name
git config user.email
git status
git diff
```

Stage only the intended file. For example, when changing this guide:

```bash
git add README.md
git status
git diff --staged
```

`git diff` shows unstaged changes; `git diff --staged` shows the exact changes
selected for the next commit. Verify the program before committing, then read
the resulting local history:

```bash
python src/main.py
git commit -m "docs: clarify sample execution and local Git verification"
git status
git log --oneline -5
git show HEAD
```

Only create a commit when an intended change is staged. If the TD02 Python work
is already committed, inspect it with `git log --oneline -- src/main.py` and
`git show <commit-id> -- src/main.py`. TD03 requires no push or Pull Request.

## Runtime dependencies

`requirements.txt` lists the project's direct dependencies:

| Package | Used by |
|---|---|
| `yfinance` | Optional Yahoo Finance terminal path |
| `dash` | Local dashboard server and layout |
| `plotly` | Dashboard comparison chart |

The Bloomberg teaching sample uses Python's standard library for loading and
normalization. Dependency installation is covered in the [TD12 setup](#install-and-run-marketpulse-td12).

## Bloomberg teaching modes

The Bloomberg stage supports two authorized classroom modes:

```text
LIVE
or
APPROVED_SAMPLE
```

`LIVE` means the instructor-approved Bloomberg environment successfully returned data.

`APPROVED_SAMPLE` means the instructor fallback assets were used for mapping and normalization work.

Important:

```text
APPROVED_SAMPLE
!=
LIVE Bloomberg evidence
```

Instructor reference:

```text
labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
```

## Student Git workflow

The collaboration model is:

```text
one team
=
one shared fork
```

Team repository naming:

```text
<owner>/esilv-marketpulse-gXX-tYY
```

Typical contribution flow:

```text
feature branch
      |
      v
commit
      |
      v
push
      |
      v
Pull Request
      |
      v
review
      |
      v
merge
```

Start with:

- [Student onboarding](docs/01_STUDENT_ONBOARDING.md)
- [Git team workflow](docs/03_GITHUB_TEAM_WORKFLOW.md)
- [Contributing guide](CONTRIBUTING.md)

Canonical instructor repository:

```text
tawounfouet/esilv-marketpulse
```

## 18-hour learning path

The 12 TDs are organized into four pedagogical waves:

```text
WAVE 1 - Foundations - 3h
TD01 Bootstrap + Linux
TD02 Python + CSV / JSON

WAVE 2 - Git and Collaboration - 6h
TD03 Git Local Workflow
TD04 Branches + Merge
TD05 Remote Branch + Pull Request
TD06 Code Review

WAVE 3 - Comparison + Yahoo Finance - 3h
TD07 Data Normalization + Comparison
TD08 Yahoo Finance

WAVE 4 - Professional Integration - 6h
TD09 Bloomberg Introduction
TD10 Bloomberg Provider
TD11 Dash Dashboard
TD12 Integration + Release
```


## Assessment checkpoints

The checkpoint phases are different from the four pedagogical waves:

```text
Checkpoint A
TD01-TD04
Foundations
25% of the TD grade

Checkpoint B
TD05-TD08
Collaboration and Data
30% of the TD grade

Checkpoint C
TD09-TD12
Integration and Release
45% of the TD grade
```

The canonical evidence specification is:

- [Evidence folders](evidence/README.md)
- [Individual Checkpoint C evidence](evidence/checkpoint-c/)
- [TD12 capture checklist](labs/TD12_INTEGRATION_AND_RELEASE.md#part-14---capture-checklist)

Screenshots complement Git history, execution and explanation. They do not replace them.

## Starter data

The repository includes illustrative educational sample data for:

```text
AAPL
SP500
```

The values are teaching data.

They are not certified historical market observations.

This keeps the first labs deterministic and inspectable before remote providers are introduced.

## Repository evolution

The repository intentionally does not expose the complete final architecture on day one.

```text
TD01-TD06
src/main.py

TD07
+ src/analytics.py

TD08
+ src/providers/yahoo_provider.py

TD09
+ docs/BLOOMBERG_FIELD_MAPPING.md

TD10
+ src/providers/bloomberg_provider.py

TD11
+ src/dashboard.py

TD12
release validation only
```

Target structure:

[Target repository structure](docs/05_TARGET_REPOSITORY_STRUCTURE.md)



## Security

Never commit:

```text
passwords
API keys
access tokens
SSH private keys
Bloomberg credentials
cloud credentials
billing information
session secrets
```

Do not copy another student's credentials.

Do not fabricate provider evidence when an external service is unavailable.


The common CORE still does not require:

```text
tests/
Dockerfile
GitHub Actions
Kubernetes
complex packaging
advanced CI/CD
advanced quantitative finance
```

Current active ADVANCED work is indexed from:

```text
docs/advanced/README.md
```

The lab-to-advanced availability map is maintained in:

```text
docs/labs/README.md
```

Instructor deep dives are indexed from:

```text
docs/instructor/deep-dives/README.md
```

Some advanced supports may exist with status:

```text
PENDING_EXTERNAL
```

Such supports are not activated as student exercises until their real delivery gate passes.

## CI and version tags (TD13)

GitHub Actions runs Ruff and then pytest for each pull request. Both checks are
required before merging into `main`. On `main`, the Release workflow runs the
same checks before computing a version from Conventional Commits.

A `feat:` commit increments the minor version and a `fix:` commit increments
the patch version. A breaking change increments the major version. Documentation
changes alone leave the latest version in place.

See the [TD13 guide](docs/TD13_CI.md), [workflow runs](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/actions)
and [annotated tags](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tags).


---

**Course:** MESIFI472326 - Python, Git, Linux  
**School:** ESILV - A4  
**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard
