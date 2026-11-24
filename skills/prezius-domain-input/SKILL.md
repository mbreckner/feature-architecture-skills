---
name: prezius-domain-input
description: "Detailed domain model for prezius-input-scs: Document and File entities, document/file upload flow, S3 integration, document locking/reset mechanics, all handlers, feature flags. Load when the question requires field-level or handler-level detail about input-scs beyond the agent's high-level overview."
---

# prezius-input-scs — Domain Model

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-input-scs._

## When to fetch the Confluence use case page

Confluence page (ID 803934510): https://confluence.bit.admin.ch/spaces/VSESYS1/pages/803934510/input-scs+-+Use+Cases

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler ("was prüft UploadFileHandler genau", "welche Regeln gelten bei LockDocuments")
- User proposes a design change to document/file handling and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview, flow, or which handlers exist
- The question is structural (entity relationships, event flow)
- The answer can come from the handler purpose column alone

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-803934510.md` first.

## Entities

### Document

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| docType | DocumentType | |
| businessPartnerId | String | |
| controlOffice | ControlOffice | |
| correlationId | String | |
| locked | boolean | |
| displayOrder | int | |
| files | List<File> | 1:N |

### File

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| fileName | String | |
| fileSize | long | |
| createdAt | Instant | |
| document | Document | M:1 |

## Key Handlers

| Handler | Purpose |
|---|---|
| CreateContextAndDocumentsHandler | Creates document context and document records |
| UploadFileHandler | Handles file upload, S3 storage, links to Document |
| DeleteFileHandler | Deletes file from S3 and DB |
| LockDocumentsHandler | Locks documents (e.g. after submission) |
| ResetDocumentsHandler | Unlocks/resets documents for re-upload |
| ConfirmContextHandler | Confirms a document context |

## Event Producers / Consumers

See agent's Event Flow Map. In short:
- **Produces:** PreziusFileUploadedEvent, PreziusFileDeletedEvent
- **Consumes:** PreziusBatch (Created/Cancelled), PreziusBillingCreated, PreziusApplication (Created/Submitted/Accepted/Approved/Deleted/DocRejected)