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

## In-place correction 1 (2026-11-30)

The user explicitly requested correcting v1 in place.
- #1A: change detection runs in every synchronization path (update event, startup and devops full synchronization), not only on the update event. Reason: race between a full synchronization and a later-consumed update event would lose the change
- #1A: two rules added. A field counts only if it changes from a non-empty value to a different value, so first population at rollout does not flood partners. A UID becoming empty does not count, because UID expiry is handled separately
- Full synchronization loads stored partners in one query; there is extra work only for changed partners
- Approved inputs (`assessment.md`, `sources/`, `decisions.md`) unchanged

## In-place correction 2 (2026-11-30)

The user explicitly chose option A for the shape of the reason field (D1 itself unchanged):
- `PreziusRegistrationUpdatedEvent` v1.3.0 gets a nullable `changeType` enum with the same values as `RegistrationChangeType`, instead of a one-value enum
- register-scs sets it for business-partner change, renewal and deletion, and leaves it `null` for legacy sync, matching and republish
- document-service creates certificates only for `BUSINESS_PARTNER_CHANGE` (plus application-based updates as today); deletions without application get no certificate (user, 2026-11-30)

## Compatibility and release
- Both schema changes are additive. Release the registry first, then document-service, then register-service, then register-ui.
- No migration or backfill.
- eSHAB submission depends on DFEA-4506 #3/#4, which is not implemented yet.
