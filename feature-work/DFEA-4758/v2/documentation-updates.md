# DFEA-4758 - Manual documentation updates for v2

These are manual documentation actions only. Do not edit the linked pages,
application repositories or prezius-architecture models through this workflow.
The approved baseline is published feature-page revision 440.

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #2A, #2I | [Application domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069428283) | BusinessPartner table and diagram; value objects | Add non-null `controlOfficeGroup` with BAZG/NE/BOTH. Keep the actual BusinessPartner projection name; no entity rename. Document BOTH migration default and Datahub backfill. |
| #2B | [Create Application](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/987333711) | `controlOffice` validation and flow before persistence | Validate agreement offices by the GP group using office tenant; preserve BAZG/ZEMK exclusion, renewal tenant constraint, marks/licences and other creation rules. Reject invalid selection before writing/publishing. |
| #2F | [Determine application start options](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/982867752) | Output and GP lookup | Return the authorized GP's group alongside the unchanged startOptions list. No ControlOffice endpoint and no opening of the employee BusinessPartner list. |
| #2I | [Application use-case catalog](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812) | Existing synchronization documentation | Add/update a dedicated SynchronizeBusinessPartnersUseCase page; a direct page URL was not identified. Specify configured EMK-role mapping F/BAZG, N/NE, other/missing/BOTH and existing single/all synchronization/event triggers. Backfill known groups before using them. |
| #3E, #3F | [Feature page](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809) | Agreement creation/deeplink modal architecture paragraphs | Filter the existing enum by the GP group; preserve preselection/open-application behavior and intersect renewal entry with the original registration tenant. No new tile/progress/status wording. |
| #1B | [Common Value Objects](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/982864901) | APPLICATION_CONTRACT source membership | Add REGISTRATION to the existing REGISTRATION_APPLICATION list. Preserve role, codes, input/output settings and display order. |
| #8A, #8D | [Create context and documents](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/824685331) | DocumentSource overview: REGISTRATION row | Keep additional registration documents for all registrations. Add conditional contract-copy handling for agreements with an originating application; include updated-event RENEWAL trigger. |
| #8D | [Input use-case catalog](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/803934510) | New document-copy use-case page | Define approved APPLICATION_CONTRACT file-set copy from application to registration, source/target IDs, original/history retention, stable retry identities and source chronology. Use existing context/file capabilities; no status transition or enlarged event payload. |
| #8D | [Upload file](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/921556330) | Persistence effects and read-only target guard | Retain publication choice/origin identity for contract files. Preserve application intern/extern behavior. User uploads must not mutate an approved registration contract snapshot. Missing legacy classification is not external by default. |
| #8D | [Delete file](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/921556584) | Mutation guard for registration contracts | Reject deletion of approved contract snapshots, without changing other document-type behavior or permissions. |
| #8D | [Confirm context](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1424924407) | Existing behavior referenced by the new copy use case | Keep application confirmation/archive/download semantics. Do not confirm the whole registration context: renewals/additional documents remain possible; lock only the contract snapshot. |
| #9 | [Feature page](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809) | Input registration-view architecture addition | Append contract retrieval/display/download with existing application-contract read/tenant checks; add AGREEMENT return navigation. Preserve all existing Input UI text and classification rules. |
| #4bB | [Available Buttons](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1526897491) | Existing agreement document-action destinations | EMK document management targets Input with registration ID/type; GP retrieval targets the existing Output dossier group. No new action or authorization rule. |
| #10C | [Publish file for Business Partner](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/824687259) | Contract-file handling, mapping and registration grouping | Reuse the existing file-upload event/flag and generic publication capability; handle external contract copies, copied-file source identity and registration business-ID grouping. Align existing consumer mapping; do not render a replacement contract or add a pipeline. |
| #10C | [Output document overview](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1362023962) | New REGISTRATION / file-upload row | Trigger: copied APPLICATION_CONTRACT with publishForBusinessPartner=true. No BBL render; source ID is copied File.id; grouping is Registration.businessId. Internal files remain private to EMK. |

## Partial Confluence update

Use [section-updates.md](section-updates.md) for the independent insertion/token
blocks. Functional changed points are #1B, #2A, #2B, #2F, #3E, #3F, #4bB,
#8A and #9; add #2I, #8D and #10C. Do not replace unrelated descriptions.
Row #9 is append-only.

The separately approved FF? capitalization/coverage-note relocation is
formatting-only. It can be omitted when applying only the functional blocks
to the existing published column; no flag coverage changes.

For the updated diagram, attach the native v2 source under the existing diagram
identity `dfea-4758-architecture`. Set the macro revision to the actual uploaded
attachment revision. The local HTML retains captured revision **13**; local v2
does not imply attachment revision 2 or establish a new published revision.

## Preserved documentation and readiness

No application state transition, audit workflow, fee, migration dataset,
permission matrix, event schema or release-policy update is introduced by this
delta. Existing FA subsections remain as published.

The inspected repositories are not claimed implementation-ready. Verify the
original feature prerequisites, including NE form/proof document codes and the
documented generic publication capability, before implementing/releasing the
delta. Do not invent missing codes or silently expand the FA allowlist.
