# DFEA-4916 - TODOs and open points

Status: 2026-12-02. Draft rows #1-#9 approved 2026-11-27, rows #3, #4, #5, #7b changed and re-approved 2026-12-02; no open business questions (`initial/draft-rows.md`); v1 Ready (2026-12-02), published; corrected in place 2026-12-07 (#3 C use cases/endpoints, positions-based draft update), republish pending (T7).

## Open TODOs

| # | TODO | Owner | Reference |
|---|---|---|---|
| T2 | `PreziusInvoiceCreatedEvent` has no `billableReferences`/`billableKind` today; new version required (FORWARD, producer first) - prerequisite for #1 A and #5 F | Implementation | #8 C |
| T3 | `DFEA_4758_AGREEMENTS` currently does not gate manual audits; audit-ui must interpret it for #6 A (#6 FF = Yes) | Implementation | #6 A, #9 |
| T7 | Republish corrected v1 (2026-12-07): replace the architecture cell with `v1/DFEA-4916-architecture.html` (diagram attachment unchanged); apply the updated #3 C rows of `v1/documentation-updates.md` | User (manual) | v1 correction |

Done 2026-12-07 (user): T1 (DFEA-4758 #7a office from `controlOffice`), T4 (ResolveInfoBannerUseCase page), T5 (v1 published). Removed: T6 (ALVA-286 will be merged before).

## Open business questions

| ID | Question | Waiting for | Affects |
|---|---|---|---|
| - | AK5.6: agreement audit form URLs (DE/FR/IT/EN) missing | EMK | #7b |
| - | AK6.3: status INVOICE_REFUNDED to be changed to INVOICE_CANCELED | BA (comment on feature page) | #3 A |

## Skill updates done (2026-11-27)

- `~/.copilot/skills/dazit-feature-architecture-html/references/description-style.md`: section "Row conventions agreed in the DFEA-4916 review" (DFEA-4758 style, omit no-change items, no code-level names, no prerequisite repetition, roles instead of profiles, Kafka migration with compatibilityMode and `1.x` wildcards, Release row content, manual Confluence TODOs, `7a`/`7b` split).
- `~/.copilot/skills/create-feature-architecture/SKILL.md`: reference to the new row conventions and row-by-row review.
- `~/.copilot/skills/feature-architecture-workflow/SKILL.md`: section 3, "Row-by-row draft table review" (full row text and "what changed" inside the question form, verify in code/registries first, persist approved rows in `initial/draft-rows.md`, re-approval of changed rows).

## Resolved 2026-11-30

- B2 (AK4.10): agreements of another tenant still count for order eligibility; covered by DFEA-4758 #11, no FA change.
- B17 (AK6.2): only the initially created costs are editable, no positions; D2 superseded; rows #3 A/C/D and #4 B updated (no version yet, so no V2).

## Resolved 2026-12-02

- B3 (AK5.6): kept; first submission of agreement application audits without upload, check applies after a further document request; manual audits unchanged; documents stay in audit context. Row #5 E refined, #7b open note removed.
- B1 (AK4.x): AKs stay on the page, already covered by DFEA-4758; no DFEA-4916 rows.
- Rows #3 C, #4 B, #5 E, #7b re-approved by the user.
- B5 (AK6.2): 3-dot menu "Rechnung bearbeiten" (D6: reuse ALVA-286 dialog) and "Rechnung freigeben"; no detail view; "Entwurf löschen" dropped. Rows #3 C and #4 B updated.
