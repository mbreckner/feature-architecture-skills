# DFEA-4944 - Impact assessment for v2

Baseline: v1 draft (superseded), page rev 46. New input: page rev 55 (only the
architecture cell changed, AKs A1-G8 unchanged), user review 2026-12-02,
PAMS profile pages, code baseline unchanged. v2 is the user's "v1.1".

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| prezius-analysis-service | Status `ABORTED` (renamed from `ANALYSIS_ABORTED`) with manual/automatic abort; integrated protocols for Kupellation Au and ED-XRF as modified submit, save-protocol and validate-protocol use cases; generated test reports handed to input-scs via the existing event; Prüfberichtseditor and lab master data; manual test reports | A1-A3, B1-B3, C1-C8, D1-D7, E1-E4, F1-F5, G0-G5 |
| prezius-analysis-ui | Unchanged scope; Prüfberichtseditor page added to the lab admin pages | A-G |
| PAMS | Abort role for experte, fachadmin, NE admin; new lab admin role for fachadmin only; read reuses `analysis_#read` | B1, C1, C3, C6, F2, F3, G2 |
| Release | Legacy path per method only while its feature flag is off | A3 |

## Architecture decisions

### D5 - Test report generation (C1, C2, D6, E4, F5) - refined

AK.C1 requires an in-app Prüfberichtseditor; v1 wrongly said "fixed templates,
no editor". The decision (generation inside analysis-service rather than
document-service) is kept; templates are now editable per lab.

**Decision/status:** Agreed 2026-12-02 (user).

### D6 - Handover of generated PDFs to input-scs (A2, E4, F5)

| Option | Pros | Cons |
|---|---|---|
| A) Reuse `PreziusLegacyFileAvailableEvent` (TEST_REPORT / ANALYSIS_PROTOCOL) | No contract change, existing input-scs consumer, same flow as legacy import | Event name says "Legacy" |
| B) New event | Clean naming | New contract and consumer in input-scs |
| C) Synchronous upload via input-scs API | Immediate feedback | Synchronous coupling, new API usage |

**Decision/status:** A, agreed 2026-12-02 (user).

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|
| B1 | G1, G3 | Abort from `RESULT_AVAILABLE` with `DONE` positions | Abort guard | Open - deferred (unchanged) |
| B2 | G2 | Abort profiles | PAMS #3 A | Extended 2026-12-02: plus `dbgr_emk_fachadmin` |
| B4 | A3 | Legacy fallback for integrated methods | Submit/import per method | Superseded 2026-12-02: only non-integrated methods; A3 = manual modal |
