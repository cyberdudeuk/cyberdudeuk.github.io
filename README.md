# cyberdudeuk: projects for better public services

[![Checks](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/workflows/checks.yml/badge.svg)](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/workflows/checks.yml)
[![Licence: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSE)

**One place to find every project, now and in future.** Guidance, open standards and working tools for data and AI in
the public sector, and some personal projects. Each lives in its own repository with its own site.

### [Open the launchpad →](https://cyberdudeuk.github.io/)

| | |
|---|---|
| **What it is** | A showcase and gateway for every public project in this account, built from one open data file |
| **Status** | Live. Not an official government service; listing a project does not mean anyone endorses it |
| **Contact** | By [contact form](https://github.com/cyberdudeuk/cyberdudeuk.github.io/issues/new?template=contact.yml) only. There is no email route |
| **Moved** | The Public AI Utility Toolkit that used to live here is now [AI Capability Governance and Implementation](https://cyberdudeuk.github.io/ai-capability-governance/). Old links redirect |

## Choose your way in

| If you… | You are | Start with | Read here |
|---|---|---|---|
| want to see what is here and try something in a browser | **Beginner** | The launchpad's suggested beginner projects | [Beginner](#beginner-finding-a-project), and the [beginner guide](docs/user-guide/beginner.md) |
| want to use a project in your work, or check whether one fits | **Intermediate** | Filter by area and level, then open a project's own site | [Intermediate](#intermediate-using-the-projects-in-your-work), and the [intermediate guide](docs/user-guide/intermediate.md) |
| want to add a project, reuse the list, or understand how it is kept current | **Advanced** | `data/projects.json` and `tools/` | [Advanced](#advanced-adding-projects-and-reusing-the-list), and the [advanced guide](docs/user-guide/advanced.md) |

## Beginner: finding a project

- Every project is a card: what it does, who it is for, its status, when it was last updated and its licence.
- **Open the site** takes you to the project. **Repository** shows its code and documents.
- Each card shows the levels it supports: Beginner, Intermediate or Advanced.
- Nothing on the launchpad tracks you: no cookies, analytics or third-party requests.

## Intermediate: using the projects in your work

| Area | Projects |
|---|---|
| AI governance | [AI Capability Governance and Implementation](https://cyberdudeuk.github.io/ai-capability-governance/) |
| Data standards and metadata | [DCAT-AP-UK](https://cyberdudeuk.github.io/dcat-ap-uk/) (proposed, not endorsed) |
| Data management and quality | [Data Asset Management capability playbooks](https://cyberdudeuk.github.io/dam-capability-playbooks/), [Public Sector Data Quality Commons](https://cyberdudeuk.github.io/dq-commons/) |
| Open government and public bodies | [OpenGovernment UK](https://cyberdudeuk.github.io/opengovernment-uk/) (pilot) |
| Starting and running a business | [Starting a business in the UK](https://cyberdudeuk.github.io/start-a-business-uk/) (prototype) |
| Finding and reusing code | [GitHub Repos Asset Catalogue](https://cyberdudeuk.github.io/github-repos-asset-catalogue/) |
| Knowledge mapping | [The Knowledge Web](https://github.com/cyberdudeuk/knowledge-web) (a single file in the repository) |
| Skills and development | [Plainspoken](https://cyberdudeuk.github.io/plainspoken/) |
| Community and heritage | [Black History and Heritage Hub](https://cyberdudeuk.github.io/black-mixed-heritage/) |
| Youth voice | [UK Youth Parliament: Amplify portal](https://github.com/cyberdudeuk/uk-youth-parliament-amplify) (in progress) |
| Experiments | [NDL PubSec MCP](https://github.com/cyberdudeuk/ndl-pubsec-mcp) |

Status is as each project states it. *Prototype* and *proposed* mean not finished and not official. To use a project at
work, read its own README and status first.

## Advanced: adding projects and reusing the list

### How it works

| Path | What it is |
|---|---|
| `data/projects.json` | The list: every project, its category, status, levels, links and licence. Also the suggested starting points |
| `data/workshop.json` | Work in development elsewhere that is not public yet. Never linked; moves to `projects.json` when it gets its own repository |
| `data/owner.json` | What the page says about its owner. Nothing personal is published unless it is written here |
| `tools/build.py` | Builds `index.html` and `404.html` from the data. Never edit those by hand |
| `tools/check_site.py` | 21 static checks, including a rebuild that must match the committed page, no third-party requests, and every asset published |
| `tools/check_browser.py` | 13 browser checks in Chrome at 1280, 390 and 320px: no sideways scroll, no console errors, filters, search, the menu and dark mode switches, the coverage map, reduced motion, the page without JavaScript, old toolkit links, and automated accessibility rules (axe-core) in light, dark and phone views |
| `tools/og.py` | Makes `og.jpg`, the picture shown when the page is shared, from the same data |
| `fonts/` | The self-hosted typeface (Space Grotesk, SIL Open Font License) so the page makes no third-party requests |
| `tools/projects_sync.py` | Daily: keeps the GitHub Project "Public Good Works" in step, one item per project with its status, area and repository activity, Status set from that activity, and a weekly status update (needs the `PROJECTS_TOKEN` secret) |
| `tools/discover.py` | Daily: lists public repositories missing from the list, gone from it, or newer than their card, and prepares a draft card and updated dates on the `routine/discover` branch for the owner to merge |
| `tests/` | Vaccination tests: every check must fail on a deliberate break |
| `ops/automation.yaml` | Every workflow, its tier, when it runs and what it may change |
| `docs/` | [Decisions](docs/adr/0001-launchpad.md) ([design](docs/adr/0003-design.md)), [defect register](docs/defect-register.md), [settings checklist](docs/repo-settings.md) |

### Add a new project

1. Add an entry to `data/projects.json` (copy an existing one; every field is checked).
2. Run `python3 tools/build.py`, then the checks below.
3. Open a pull request. Publishing happens when it is merged and every check passes again.

The daily discovery routine opens an issue when a new public repository appears and prepares its draft card on the `routine/discover` branch, with a one-click link to open the pull request, so no project is missed and nothing reaches the launchpad or the profile README without a person merging it.

### Build and check locally

```bash
pip install -r requirements.txt
python3 tools/build.py
python3 tools/check_site.py
python3 -m unittest discover -s tests -v
python3 tools/check_browser.py   # needs Chrome; set CHROME to its path
python3 tools/og.py              # after changing the projects: refresh the share picture
```

### Reuse the list

`data/projects.json` is open data, and the page carries the same list as schema.org JSON-LD, so other sites and tools
can read it.

## Governance and licence

| | |
|---|---|
| Code licence | [MIT](LICENSE) |
| Text | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This is personal work, not Crown copyright, so the Open Government Licence does not apply. Each project has its own licence, shown on its card |
| Accessibility | [Accessibility statement](ACCESSIBILITY.md) |
| Security | [SECURITY.md](SECURITY.md) |
| Support | [SUPPORT.md](SUPPORT.md) |
| Conduct | [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| Contributing | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Changes | [CHANGELOG.md](CHANGELOG.md) |
| Citation | [CITATION.cff](CITATION.cff) |

## Maintainers

One maintainer by design, with AI-assisted upkeep. See [MAINTAINERS.md](MAINTAINERS.md) for how it is kept up and what happens if the maintainer is unavailable.
