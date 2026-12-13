---
name: auraretail-preflight
description: >-
  Preflight and readiness validation skill for Code Vipassana Season 17 (Skill Ville)
  AuraRetail labs. Use before starting any of the 5 Agentic Data Science labs to
  verify .env configuration, required CLIs (gcloud, bq, python), and repo structure.
---

# AuraRetail Preflight & Validation Skill

Run this skill before executing any AuraRetail lab (`project-01` through `project-05`) to catch missing configuration or CLI issues early.

## Workflow
1. **Check Local Tools:** Verify `python`, `git`, `gcloud`, and `bq` are available on `PATH`.
2. **Validate Environment File:** Run `python scripts/preflight_check.py --env-file .env` (or `.env.example` for a dry run) to confirm required variables (`PROJECT_ID`, `REGION`, `PRINCIPAL_EMAIL`) are set and non-placeholder.
3. **Verify Repo Layout:** Confirm `infra/`, `sql/`, `data/`, and `notebooks/` exist in the target lab directory.
4. **Report & Remediate:** If any check fails, print the exact command to fix it (e.g., `gcloud auth login`, `cp .env.example .env`) before proceeding.
