---
name: prezius-domain-leaf-services
description: "Detailed domain model for the four leaf services: prezius-validation-scs (PositionContext with FormalExam/MaterialExam/Validation/Complaint), prezius-document-service (PDF generation via Docbox/Chartera, pure reactor), prezius-hallmarking-scs (Hallmarking execution records, type/method/tool per position), prezius-businesspartner-matching-scs (legacy owner to DataHub BP matching). Load when the question requires field-level or handler-level detail about any of these four services."
---

# Leaf Services — Domain Models

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-*._

This skill bundles four small leaf services to save token overhead. If you need only one, jump to its section.

## When to fetch Confluence use case pages

This skill covers four services, each with its own Confluence page:

| Service | Page ID | URL |
|---|---|---|
| validation-scs | _TODO: add when known_ | _TODO_ |
| document-service | 824687249 | https://confluence.bit.admin.ch/spaces/VSESYS1/pages/824687249/document-service+-+Use+Cases |
| hallmarking-scs | 918276293 | https://confluence.bit.admin.ch/spaces/VSESYS1/pages/918276293/hallmarking-scs+Use+Cases |
| businesspartner-matching-scs | 933274732 | https://confluence.bit.admin.ch/spaces/VSESYS1/pages/933274732/businesspartner-matching+-+Use+Cases |

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler in one of these services
- User proposes a design change to one of these services and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview or which entities/handlers exist
- The question is structural (entity relationships, event flow)
- The answer can come from the field/handler tables in this skill

Only fetch the page for the specific service in question, not all four.

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für [service] für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-<pageId>.md` first.

---

## prezius-validation-scs

### Entities

**PositionContext** (positionId is PK):
- positionId(UUID, PK)
- orderId, orderBusinessId, controlOffice
- owns FormalExam, MaterialExam, Validation, Complaint (all 1:1)

**FormalExam / MaterialExam / Validation** (similar structure):
- id, status (ExamStatus: ONGOING / CONFORM / NOT_CONFORM)
- counts, comments

**Complaint:**
- immediateCompliance
- contestedBatchCount, contestedPieceCount
- complaintControlFeeHours

### Feature Flags

None.

### Event Producers / Consumers

- **Produces:** PreziusFormalExam/MaterialExam/Validation/Complaint Updated
- **Consumes:** PreziusOrderMaterialReceived, PreziusBatch Cancelled/Modified

---

## prezius-document-service

**Pure consumer/reactor.** No JPA entities, only value objects (records). Generates PDFs via Docbox/Chartera.

### Responsibilities

- Creates cost summary documents (hallmarking/analysis)
- Creates registration documents in 4 languages (de/fr/it/en)
- Publishes invoice/test report files to Docbox

### Feature Flags

- `PREZIUS_DFEA_3981_EMK_IMPROVEMENT` — toggles test report flow

### Event Consumers

- PreziusOrderMaterialSent, PreziusBatchCreated
- PreziusBillingCreated
- PreziusFileUploaded
- PreziusRegistration Created/Updated

Does not produce events.

---

## prezius-hallmarking-scs

**Purpose:** Manages hallmarking execution records — what type/method/tool was used for each position. Downstream leaf service that reacts to order/batch events.

### Entities

**Hallmarking:**
- id (UUID)
- hallmarkingType (SINGLE_SWISS / SINGLE_INTERNATIONAL / DOUBLE)
- hallmarkingMethod (MECHANICAL / LASER / BOTH)
- hallmarkingToolReference (String)
- positionContext (@ManyToOne)
- creationDate, deletionDate (soft-delete)

**PositionContext** (local projection of order position):
- positionId (UUID, PK)
- orderId, orderBusinessId, controlOffice
- hallmarkings: List (@OneToMany)

### Key Handlers

| Handler | Purpose |
|---|---|
| CreateHallmarkingHandler | Creates hallmarking record for a position |
| UpdateHallmarkingHandler | Updates type/method/tool |
| DeleteHallmarkingHandler | Soft-deletes hallmarking |
| SetPositionHallmarkingDoneHandler | Marks position done → produces PreziusPositionHallmarkingDoneEvent |
| MarkHallmarkingDoneIfPieceCountZeroHandler | Auto-marks done if contestedPieceCount covers all pieces |

### Service Boundaries

| Concern | Owner |
|---|---|
| Orders, positions, batches, lifecycle | prezius-order-scs |
| Formal/material exam, complaints | prezius-validation-scs |
| Hallmarking records, hallmarking-done flag | prezius-hallmarking-scs |

### Feature Flags

None.

### Event Producers / Consumers

- **Produces:** PreziusPositionHallmarkingDone
- **Consumes:** PreziusBatch Created/Cancelled/Modified, PreziusComplaintUpdated

---

## prezius-businesspartner-matching-scs

**Purpose:** Enables operators to manually match legacy owners (from old EMK system) to new DataHub business partners. Produces `PreziusBusinessPartnerMatchedEvent` consumed by register-scs.

### Entities

**BusinessPartner** (local copy synced from DataHub):
- id (String, PK)
- name
- address fields
- phoneNumber, email

### Value Objects (fetched from register-scs)

**LegacyOwner:**
- id (UUID)
- name, address fields
- contactPerson
- registrations (List)
- matchedBusinessPartnerId, matchedAt

### Key Handlers

| Handler | Purpose |
|---|---|
| MatchBusinessPartnerHandler | Links legacy owner IDs to a business partner → publishes match event |
| GetUnmatchedLegacyOwnersHandler | Fetches unmatched legacy owners from register-scs |
| SearchBusinessPartnersHandler | Searches local BP copy |
| SynchronizeBusinessPartnersHandler | Syncs all BPs from DataHub |

### Feature Flags

- `PREZIUS_TEST_FEATURE_FLAG` (placeholder only)

### Event Producers / Consumers

- **Produces:** PreziusBusinessPartnerMatched
- **Consumes:** DatahubBusinesspartner Created/Updated