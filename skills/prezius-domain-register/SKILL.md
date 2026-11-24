---
name: prezius-domain-register
description: "Detailed domain model for prezius-register-scs: Registration/MarkRegistration/LicenceRegistration full fields with discriminators, RegistrationStatus computation, RegistrationChangeReason/Type enums, registration creation flow from PreziusApplicationApprovedEvent, expiration handling, legacy data sync, all handlers, feature flags. Load this when the question requires field-level, handler-level, or creation-flow detail beyond the agent's high-level overview."
---

# prezius-register-scs — Domain Model

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-register-scs._

## When to fetch the Confluence use case page

Confluence page (ID 892452050): https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892452050/register+-+Use+Cases

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler ("was prüft CreateRegistrationHandler genau", "welche Validierungen bei RenewRegistrations")
- User proposes a design change to handler behavior and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview, flow, or which handlers exist
- The question is structural (entity relationships, discriminators, event flow)
- The answer can come from the handler purpose column alone

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-892452050.md` first.

## Registration Entity (abstract, SINGLE_TABLE, discriminator=TYPE)

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| type | RegistrationType | MARK / LICENCE (discriminator) |
| businessId | String | generated |
| businessPartner | OnboardedBusinessPartner | @ManyToOne |
| legacyOwner | LegacyOwner | @ManyToOne |
| pdfDocumentId | DocumentId | @Embedded (en/de/fr/it UUIDs) |
| appliedOn / registeredOn / validFrom / lastRenewalOn / expiresOn / deletedOn | LocalDate | |
| remark | String | |
| expirationWarningSentAt / expirationNoticeSentAt | LocalDateTime | |
| nextSurveillanceDueOn | LocalDate | Sets the date, when the next market surveillance of the registration is due. |
| licenceRegistrationId | LicenceRegistration | @ManyToOne |

**Status is computed:** `ACTIVE` if `deletedOn == null && !isExpired()`, else `INACTIVE`.

## MarkRegistration extends Registration (disc: "MARK")

- markType: MarkType
- charactersCombination
- numbersCombination
- elevated (boolean)
- markFrames: Set
- markDescriptors: Set
- markImageSourceRegistrationId: UUID

## LicenceRegistration extends Registration (disc: "LICENCE")

- licenceType: LicenceType

## Key Enums

- **RegistrationStatus:** ACTIVE, INACTIVE (computed, not persisted)
- **RegistrationChangeReason:** APPLICATION, EXPIRATION, LEGACY_DATA_SYNCHRONIZATION
- **RegistrationChangeType:** REGISTRATION, RENEWAL, DELETION, BUSINESS_PARTNER_CHANGE, TRANSFER_OF_MARK

## How Registrations Are Created

**Main trigger:** `PreziusApplicationApprovedEvent` from application-scs.

Dispatch based on ApplicationType:

- `NEW_REGISTRATION` → CreateRegistrationHandler (fetches RegistrationApplication via REST from application-scs public API)
- `RENEWAL` → RenewRegistrationsHandler
- `DELETION` → DeleteRegistrationsHandler

For NEW_REGISTRATION, based on registrationDetailType:

- `RESPONSIBILITY_MARK` → single MarkRegistration
- `INDIVIDUAL_MELTERS_LICENCE` → LicenceRegistration + linked MarkRegistration (INDIVIDUAL_MELTERS_MARK)
- `INDIVIDUAL_MELTERS_MARK` → additional mark linked to existing licence

## Key Handlers

For business rules, validations, and side-effects of each handler, see the Confluence use case page linked at the top of this skill. The "Purpose" column is a one-line summary only.

| Handler | Purpose |
|---|---|
| CreateRegistrationHandler | Creates registrations from approved application |
| RenewRegistrationsHandler | Renews registration + child marks |
| DeleteRegistrationsHandler | Soft-deletes registration + child marks |
| ProcessExpiredRegistrationsHandler | Scheduled: deactivates expired, sends notice |
| NotifyAboutUpcomingExpirationHandler | Scheduled: warns about upcoming expiration |
| SynchronizeLegacyDataHandler | Syncs from legacy Oracle EMK DB |
| SearchRegistrationHandler | Search with filters/pagination |

## Event Producers / Consumers

See agent's Event Flow Map. In short:
- **Produces:** PreziusRegistration Created/Updated
- **Consumes:** PreziusApplicationApproved (MAIN TRIGGER), PreziusBusinessPartnerMatched, DatahubBusinesspartner Created/Updated