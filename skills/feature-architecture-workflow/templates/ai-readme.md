# {{feature_key}} - AI records

Resume from this file, not conversation memory alone:

1. Read `state.json` for the actual phase, active review, approvals and corrections.
2. Read `../README.md`, `../decisions.md`, `../versions.md` and the active
   review's `assessment.md`.
3. Read that review's `ai/analysis.md` and `ai/sources/manifest.json`, then the
   relevant saved sources and code baseline.
4. For a numbered version, read `vN/ai/changes.json` from the feature root.
   It owns the generated change views and the complete FA-row/subsection
   comparison. Do not infer unchanged points from an old narrative.

Each review/version has its own `ai/` area. `analysis.md` and `sources/` are
approved inputs. Version `changes.json`, validation and renderer reports are
output records. Ready fingerprints protect all version files in both areas.

Root `decisions.md` owns the current agreed decisions/business answers. Its
version copy is a frozen snapshot. Evidence must not silently override either.
Keep raw sources verbatim; never store credentials or private reasoning logs.
Do not hand-edit `state.json` or immutable Ready artifacts.
