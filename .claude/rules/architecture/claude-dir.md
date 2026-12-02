---
paths:
  - ".claude/**"
---

# Claude's project setup

- Put project settings in `settings.json`, and the scripts of any hook it registers in `hooks/`.
- Put a convention for one area or file type in `rules/<topic>.md` with a quoted `paths` list; anchor a root file with a leading `/`, because a pattern without `/` matches that name in every folder.
- Keep every rule file at 50 lines or fewer, frontmatter included; split a longer one by topic into its own rules.
- Put a subagent in `agents/auditors/`, `agents/docs-maintainers/` or `agents/testers/`, and set its `model` (Sonnet for executors and simple auditors, Opus for adversarial, critical or broad reviews) and `effort`.
- Put a project skill in `skills/<skill>/`.
- Put a document template and its fill procedure in the `docs-maintenance` skill, and any other template in `templates/` with its procedure in `references/`.
- Keep no maintainer records (decisions, debt, specs, plans, audits, handoffs or memory) in the repository: it is public, and the owner retired them on 2026-11-26.