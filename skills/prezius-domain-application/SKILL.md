---
name: prezius-domain-application
description: "Detailed domain model for prezius-application-scs: Application entity full fields, ApplicationStatus state machine with all transitions and guards, ApplicationType (NEW_REGISTRATION/RENEWAL/DELETION), DocumentStatusTracker, ApplicationStartOption mapping, all handlers, feature flags, and public API. Load this when the question requires field-level, handler-level, or state-transition-level detail beyond the agent's high-level overview."
---

# prezius-application-scs — Domain Model

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-application-scs._

## When to fetch the Confluence use case page

Confluence page (ID 1107593812): https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812/application+-+use+cases

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler ("was prüft ApproveApplicationHandler genau", "welche Felder sind bei CreateApplication required")
- User proposes a design change to handler behavior and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview, flow, or which handlers exist
- The question is structural (entity relationships, state machine, event flow)
- The answer can come from the handler purpose column alone

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-1107593812.md` first.

## Application Entity

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| registrationDetailType | RegistrationDetailType | |
| applicationType | ApplicationType | NEW_REGISTRATION, RENEWAL, DELETION |
| applicationFlowType | ApplicationFlowType | PENDING, COMPLETED, NOT_NEEDED |
| status | ApplicationStatus | see state machine below |
| auditStatus | ApplicationStatus | see state machine below |
| businessId | String | generated, unique |
| businessPartner | BusinessPartner | @ManyToOne |
| documentStatusTrackers | Set<DocumentStatusTracker> | @OneToMany, tracks uploaded docs |
| applicationStatusHistory | List<ApplicationStatusHistory> | @OneToMany, ordered by changedAt |
| markImageSourceRegistration | RegistrationReference | @ManyToOne |
| markImageSourceType | MarkImageSourceType | UPLOAD / FROM_EXISTING_REGISTRATION |
| requiredRegistrationId | UUID | links to existing registration |
| subjectRegistrationId | UUID | for RENEWAL/DELETION: the registration being renewed/deleted |
| businessActivity | String | |
| invoiceDocumentLink | String | |
| createdAt / modifiedAt / paidAt | Instant | |

Factory methods: `createNewRegistration()`, `createRenewal()`, `createDeletion()`. All start in DRAFT.

## ApplicationStatus (enum)

Format: `STATUS(DocumentGate, phase)`

- `DRAFT(SUBMISSION, 1)`
- `SUBMITTED(SUBMISSION, 2)`
- `CUSTOMER_REVIEW_REQUESTED(SUBMISSION, 2)`
- `AWAITING_CUSTOMER_ACTION(APPROVAL, 3)`
- `AWAITING_PAYMENT(APPROVAL, 3)`
- `READY_FOR_APPROVAL(APPROVAL, 4)`
- `FINAL_REWORK_REQUESTED(APPROVAL, 4)`
- `APPROVED(null, 5)`
- `CANCELLED(null, 5)`

Each status has a DocumentGate (SUBMISSION or APPROVAL) and a phase number.

## ApplicationType (enum)

`NEW_REGISTRATION`, `RENEWAL`, `DELETION`. Also exists as local copy in billing-scs.

## State Machine (YAML-configured, per ApplicationType)

### NEW_REGISTRATION (full flow)

```
DRAFT → SUBMITTED
CUSTOMER_REVIEW_REQUESTED → SUBMITTED
SUBMITTED → {AWAITING_CUSTOMER_ACTION, CUSTOMER_REVIEW_REQUESTED, CANCELLED}
AWAITING_CUSTOMER_ACTION → {AWAITING_PAYMENT, CANCELLED}
AWAITING_PAYMENT → {READY_FOR_APPROVAL, CANCELLED}
FINAL_REWORK_REQUESTED → READY_FOR_APPROVAL
READY_FOR_APPROVAL → {APPROVED, FINAL_REWORK_REQUESTED, CANCELLED}
```

### RENEWAL (short flow)

```
DRAFT → SUBMITTED
CUSTOMER_REVIEW_REQUESTED → SUBMITTED
SUBMITTED → {AWAITING_PAYMENT, CUSTOMER_REVIEW_REQUESTED, CANCELLED}
AWAITING_PAYMENT → {APPROVED, CANCELLED}
```

### DELETION

```
DRAFT → READY_FOR_APPROVAL
READY_FOR_APPROVAL → {APPROVED, CANCELLED}
```

### Guards

- ActorTypeGuard
- DocumentsUploadedGuard
- InvoiceNotPaidGuard
- InvoicePaidGuard

## ApplicationStartOption (enum, 12 values)

Maps user-facing start choices to RegistrationDetailTypes. Example: `MELTERS_LICENCE_AND_MARK` creates both MELTERS_LICENCE + MELTERS_MARK.

## DocumentStatusTracker

Tracks per-document upload status against required versions per DocumentGate.

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| application | Application | @ManyToOne |
| documentType | DocumentType | see DocumentType in general enums |
| documentGate | DocumentGate | SUBMISSION, APPROVAL |
| requiredVersion | DocumentGate | SUBMISSION, APPROVAL (Indicates the ApplicationStatus that this document requirement unlocks.When the Application transitions to this targetStatus, all DocumentStatusTrackers with the same targetStatus must be fulfilled) |
| requiredVersion | int | The document version that is currently expected by the authority. Starts at 1 when the Application is created. Incremented by requestReupload() whenever the authority requires a new upload. |
| uploadedVersion | int | The version number of the most recent uploaded file. Starts at 0 (no file yet). Incremented by trackNewUpload() after each accepted upload event. |
| uploadedFileNames | String | comma separated list of file names that have been uploaded. |
| lastUploadedAt | Instant | Timestamp of the last successful upload (null if none). |
| lastUploadedFileId | UUID | Reference to the file ID of the last uploaded file (from prezius-input service). |
| optimisticLockVersion | long | Used only for optimistic locking (@Version). |

Methods:
- `isFulfilled()`
- `requestReupload()`
- `trackNewUpload(fileId)`

## ApplicationStatusHistory

Tracks status changes

| Field | Type | Notes |
|---|---|---|
| id | UUID | PK |
| application | Application | @ManyToOne |
| status | ApplicationStatus | see ApplicationStatus |
| changedAt | Instant | when did the status change |
| comment | String | - |

## RegistrationReference

Copy of Registration domain object of prezius-register-scs.

| Field | Type | Notes |
|---|---|---|
| registrationId | UUID | PK |
| businessId | String | - |
| businessPartner | BusinessPartner | @ManyToOne |
| registrationDetailType | RegistrationDetailType | |
| appliedOn | LocalDate | - |
| registeredOn | LocalDate | - |
| expiresOn | LocalDate | - |
| deletedOn | LocalDate | - |
| markImageSourceRegistration | RegistrationReference | @ManyToOne |

## Key Handlers

For business rules, validations, and side-effects of each handler, see the Confluence use case page linked at the top of this skill. The "Purpose" column is a one-line summary only.

| Handler | Purpose |
|---|---|
| CreateApplicationHandler | Create DRAFT application |
| SubmitApplicationHandler | BP submits application |
| AcceptApplicationHandler | Employee accepts |
| ApproveApplicationHandler | Employee approves → triggers registration creation via event |
| CancelApplicationHandler | Cancel application |
| RequestCustomerRevisionHandler | Request document revision from customer |
| MarkApplicationsAsPaidHandler | React to invoice paid event |
| MarkDocumentsAsUploadedHandler | React to file uploaded event |
| DetermineStartOptionsHandler | Which application types can be started |
| DetermineAvailableActionsHandler | Available status/other actions for UI |

## Public API

`GET /public-api/applications/{applicationId}` returns RegistrationApplicationDto with fields:
- businessPartnerId
- registrationDetailType
- status
- submittedAt
- markImageSourceRegistrationId
- subjectRegistrationId
- requiredRegistrationId
- applicationType