# DFEA-4944 - Impact assessment for v3

Baseline: v2 draft (superseded). Sources unchanged (page rev 55, AKs A1-G8
unchanged); new user context 2026-12-02 15:33.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| prezius-analysis-service | Unchanged scope; CSV export/import for the integrated methods depends on open B4 (proposal: only the other methods) | A2, A3 |
| prezius-analysis-ui | CSV export / "csv importieren" visibility depends on B4 | A2 |
| PAMS | Concrete role names: `analysis_#delete` (abort), `prezius_@analysis-masterdata_#update` (lab master data and Prüfberichtseditor write) | B1, C1, C3, C6, F2, F3, G2 |
| Release | One feature flag for the whole feature | - |

## Architecture decisions

### D7 - Feature flag granularity (release)

| Option | Pros | Cons |
|---|---|---|
| A) One feature flag for the whole feature | Usual practice (one flag per feature), simple | Abort (G) waits for the lab release; both methods go live together |
| B) G without flag, one flag for the lab part | Abort released early via PAMS role | Two release mechanisms |
| C) Abort flag + one flag per method (v1/v2) | Progressive go-live per method | Several flags, unusual |

**Decision/status:** A, agreed 2026-12-02 (user). Supersedes the v1/v2 release row.

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|
| B1 | G1, G3 | Abort from `RESULT_AVAILABLE` with `DONE` positions | Abort guard | Open - deferred (unchanged) |
| B4 | A2, A3 | Does the CSV export/import stay for Kupellation Au / ED-XRF or only for the other methods? | Submit (#1 E), result import, UI buttons (#2 D) | Reopened 2026-12-02, asked to the business by the user; proposal: only the other methods |
