# AuraRetail Preflight & Validation Skill (Skill Ville)

A standalone **Agent Skill** built for **Code Vipassana Season 17 (Skill Ville)** that automates preflight environment checks, `.env` validation, and readiness verification across the 5-part *Agentic Data Science on Google Cloud* stack.

## What This Skill Does
- Validates `.env` configuration (`PROJECT_ID`, `REGION`, `PRINCIPAL_EMAIL`) against `.env.example` before running lab scripts.
- Checks local prerequisites (`python`, `gcloud`, `bq`, `git`) and reports missing tools with exact install/auth commands.
- Verifies repository structure for AuraRetail labs (`infra/`, `sql/`, `notebooks/`, `data/`).

## Repository Structure
```text
.
├── .agents/
│   └── skills/
│       └── auraretail-preflight/
│           └── SKILL.md
├── scripts/
│   └── preflight_check.py
└── README.md
```

## Quick Start
```bash
python scripts/preflight_check.py --env-file .env.example
```

## License
Apache-2.0
