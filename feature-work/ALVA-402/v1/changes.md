# ALVA-402 - Changes in v1

**Base:** initial assessment (`initial/assessment.md`), approved by the user on 2026-11-30.

## Scope
- Initial version. Change description only, without a diagram or Confluence HTML (user request, `sources/additional-context.md`).
- Components: prezius-register-service (#1 A-D), prezius-register-ui (#2 A), prezius-document-service (#3 A), message types (#4).

## Decisions applied
- D1 A: update reason on `PreziusRegistrationUpdatedEvent` v1.3.0
- D2 A: lazy Infoblatt regeneration through `modifiedAt`
- D3 B: reuse `BUSINESS_PARTNER_CHANGE` with changed data categories (the recommendation was a new change type)
- D4 A: `PreziusPublishRegistrationCommand` v1.1.0 with trigger `BUSINESS_PARTNER_CHANGE`, emitted now
- B1: one notification per partner with deeplinks per Geschäfts-ID. Deeplink handling is interpreted from the ticket
- B2-B5 as recorded in `decisions.md`; DFEA-4506 AK4.0 (internal notification) excluded

## Compatibility and release
- Both schema changes are additive. Release the registry first, then document-service, then register-service, then register-ui.
- No migration or backfill.
- eSHAB submission depends on DFEA-4506 #3/#4, which is not implemented yet.
