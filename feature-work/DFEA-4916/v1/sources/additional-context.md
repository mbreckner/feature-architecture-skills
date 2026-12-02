# Additional User Context — DFEA-4916

## 2026-11-27 — Initial workflow request (clarifies scope & prerequisites; raises open architecture decision D1)

- **Prerequisite relationship to DFEA-4758 (clarifies baseline):**
  `DFEA-4916` is Part 2 of [DFEA-4758 — EMK - Marken / Bewilligungen – Gesuche für Vereinbarungen](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758+EMK+-+Marken+Bewilligungen+%E2%80%93+Gesuche+f%C3%BCr+Vereinbarungen) (captured at Confluence revision 393). Changes specified in `DFEA-4758` are **not yet implemented in code** and must be treated as the planned Part-1 baseline on top of which `DFEA-4916` builds (neither re-implementing `DFEA-4758` scope unnecessarily nor assuming `DFEA-4758` already exists in the inspected Git checkouts).
- **Requested workflow step:**
  Do not generate the architecture diagram yet. Provide a first draft of the feature architecture table, surface open business and architecture questions, and ask about decisions to be taken before creating a versioned artifact.
- **Explicit open architecture question raised by user (tracked as `D1`):**
  `ManualAuditCase`s (for agreements) now trigger invoice creation in `prezius-billing-scs`, whereas `ApplicationAuditCase`s are billed via the parent application's invoice (which starts in a new `DRAFT` status so EMK employees can add custom/audit costs before release). Consequently, audit cases reference two kinds of invoices: `billableKind = APPLICATION` for `ApplicationAuditCase` and another kind for `ManualAuditCase`. Should `prezius-billing-scs` introduce a new `BillableKind.AUDIT`, or is there a better alternative?

## 2026-12-02 — Answers to B3 and B5 (clarify AK5.6 and AK6.2; no override)

- **B3 (AK5.6) — clarifies:** The AK part is kept: "Für Gesuch-Audits: Es muss nicht geprüft werden, ob der GP bereits Dokumente hochgeladen hat, da dies ggf. bereits im Gesuch geschieht. Der GP kann somit sein Audit auch direkt einreichen. Für manuelle Audits: die Prüfung, ob ein Dokument unter "Nachweise" hochgeladen wurde, bleibt bestehen." Follow-up: there is still an audit context for documents in input-scs, and an employee can still request more files from the GP; only when the status initially changes to REVIEWING_DOCUMENTS is no upload required.
- **B5 (AK6.2) — clarifies:** The 3-dot menu of the invoice overview gets "Rechnung bearbeiten" (update the cost of the single position; reuse the "Rechnung korrigieren" dialog where sensible, otherwise a new one) and "Rechnung freigeben" (working label; DRAFT -> REQUESTED, sends the invoice to Pajar etc.). There will be no detail view for agreement invoices; nothing additional to do.
- **Follow-up decisions (question form):** D6 = A (reuse the ALVA-286 dialog "Rechnungspositionen korrigieren" in an edit-draft mode); the manual action "Entwurf löschen" is dropped (drafts are deleted only via events, AK6.3).

## 2026-12-02 — Answer to B1 (clarifies AK4.x scope; no override)

- User: "AK4.0 stays, AK4.1.A stays (but is already implemented in DFEA-4758), AK4.7 stays (also already implemented), AK4.10 stays".
- Interpretation recorded by the coordinator: the AK4.x items remain on the DFEA-4916 page but need no DFEA-4916 architecture rows. AK4.1/4.1.A are part of DFEA-4758 rev 393 (AK4.1 was not mentioned by the user and is treated like AK4.1.A). AK4.7 is covered by DFEA-4758 per the user. AK4.10 is covered by DFEA-4758 #11 (B2). AK4.0 is the status diagram reflected in row #3.
