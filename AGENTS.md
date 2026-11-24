# Prezius feature architecture workspace

This repository is the source of truth for the architecture skills, the reused
agents, and all feature work. Personal Copilot folders are deployment targets,
not the place to edit these sources.

- For a feature architecture request, load `feature-architecture-workflow`.
  Start with the initial assessment and wait for explicit user approval before
  creating a numbered architecture version.
- Store feature inputs, decisions and outputs in `feature-work/<DFEA-KEY>/`.
  Never create feature folders elsewhere, including directly under
  `~/development`.
- Write architecture artifacts in English. Match the user's English or German
  in conversation. Preserve actual identifiers and quoted UI labels.
- DFEA-4758 is the reference for the description style, not assumed feature
  scope. Keep the existing draw.io visual conventions.
- Read application repositories and Confluence pages without modifying them.
  No automatic pulls, branch changes, code changes or Confluence publication.
- Preserve ready versions. Changed requirements or decisions produce a new
  review and a new version, not edits to previous versions.
- Do not deploy to personal Copilot folders unless requested. The copy script
  overwrites matching installed files but leaves unrelated skills and agents.

Run checks with `python3 scripts/run_tests.py`. The tag `original-skills` marks
the byte-for-byte original skills and agents; never amend that baseline.
