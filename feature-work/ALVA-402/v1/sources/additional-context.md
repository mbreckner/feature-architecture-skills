# ALVA-402 - Additional context

## 2026-11-30 - User (Markus Breckner)

Type: **clarifies** the ticket (no AK overridden).

- ALVA-402 is a single ticket (Jira type Bug), not a DFEA feature. It must be finished before **2026-12-09**.
  The ticket note "Mit Marta klären ob das im Scope ist" is therefore treated as resolved: in scope.
- No feature architecture diagram and no Confluence architecture-cell HTML are needed; only a short
  description of the changes required to fulfil the ticket.
- Intended technical direction (user): track relevant changes of business partners (fields listed in the
  ticket), publish the needed events, and update `modifiedAt` of all **active** registrations of the
  business partner (so the outdated-document check regenerates the registration document).

## Workflow note

The workflow helper (`feature_work.py`) only accepts `DFEA-<n>` keys. The folder `feature-work/ALVA-402/`
was therefore created manually with the same layout (`initial/`, `sources/`, `decisions.md`); helper
state (`state.json`, approval fingerprints, versions) is not used for this ticket.
