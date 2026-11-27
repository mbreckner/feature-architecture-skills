# Additional User Context — DFEA-4916

## 2026-11-27 — Initial workflow request (clarifies scope & prerequisites; raises open architecture decision D1)

- **Prerequisite relationship to DFEA-4758 (clarifies baseline):**
  `DFEA-4916` is Part 2 of [DFEA-4758 — EMK - Marken / Bewilligungen – Gesuche für Vereinbarungen](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758+EMK+-+Marken+Bewilligungen+%E2%80%93+Gesuche+f%C3%BCr+Vereinbarungen) (captured at Confluence revision 393). Changes specified in `DFEA-4758` are **not yet implemented in code** and must be treated as the planned Part-1 baseline on top of which `DFEA-4916` builds (neither re-implementing `DFEA-4758` scope unnecessarily nor assuming `DFEA-4758` already exists in the inspected Git checkouts).
- **Requested workflow step:**
  Do not generate the architecture diagram yet. Provide a first draft of the feature architecture table, surface open business and architecture questions, and ask about decisions to be taken before creating a versioned artifact.
- **Explicit open architecture question raised by user (tracked as `D1`):**
  `ManualAuditCase`s (for agreements) now trigger invoice creation in `prezius-billing-scs`, whereas `ApplicationAuditCase`s are billed via the parent application's invoice (which starts in a new `DRAFT` status so EMK employees can add custom/audit costs before release). Consequently, audit cases reference two kinds of invoices: `billableKind = APPLICATION` for `ApplicationAuditCase` and another kind for `ManualAuditCase`. Should `prezius-billing-scs` introduce a new `BillableKind.AUDIT`, or is there a better alternative?
