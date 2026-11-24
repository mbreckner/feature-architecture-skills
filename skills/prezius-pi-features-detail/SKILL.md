---
name: prezius-pi-features-detail
description: "Detailed breakdowns of PI34, PI35, and PI36 features with Confluence page IDs and feature-specific scope (new ApplicationTypes, billing changes, new fields, state graph extensions). Load when the question requires specifics about a DFEA feature beyond name and title, or when you need the Confluence URL for a feature."
---

# PI Features — Detail Reference

_Stand: 06.08.2026._

## When to fetch a feature Confluence page

Each feature below lists a Confluence page ID. The bullet points in this skill are a summary only. The full Confluence page contains acceptance criteria, mockups, edge cases, and decision history.

Fetch the page only when at least one of these applies:
- User asks about acceptance criteria, edge cases, or open questions for a specific DFEA
- User proposes a design or implementation approach and asks for impact or evaluation
- User asks "what exactly does this feature do" beyond the bullet summary
- The summary in this skill is insufficient to answer the question

Do NOT fetch when:
- User asks which DFEAs are in PI34/PI35/PI36
- User asks for the high-level scope of a feature (the bullets cover that)
- The answer can come from the cost, FeeRubric, or new-fields information already listed

Only fetch the page for the specific DFEA in question, not all of them.

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für DFEA-XXXX laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-<pageId>.md` first.

Base URL: `https://confluence.bit.admin.ch/spaces/EMK/pages/<id>`

## PI34 Features (implemented, in code)

_Details are in code and service-specific skills. Only Confluence page IDs retained for reference._

| DFEA | Title | Confluence Page ID |
|---|---|---|
| DFEA-3314 | Integration Gesuch Indiv. Schmelzbewilligung | 679356806 |
| DFEA-3311 | Bewirtschaftung (Erneuerungen, Löschungen) | 679356014 |
| DFEA-4374 | Markenbildverwaltung / Ablösung eSHAB URL | 1316049227 |
| DFEA-3317 | Zertifikate | 679357136 |
| DFEA-4475 | Ergänzte Funktionalität für Verrechnung und Korrekturen | 1370141629 |

## PI35 Features (in implementation, locked)

### DFEA-4557 — Aktivierung Gesuch Ankaufsregistrierung

- Confluence: 1443848132
- Adds PURCHASE_REGISTRATION ApplicationType
- Introduces ApplicationFlowType enum (FULL / SHORT / DELETION)
- Refactors state-graph keys from {new-registration, renewal, deletion} to {full, short, deletion}
- Billing: CHF 2000 (FeeRubric PURCHASE_MELTING_GOODS, 531003332)
- Periodic billing every 4 years

### DFEA-4503 — Aktivierung Gesuche Ankaufsbewilligung + Bankedelmetalle

- Confluence: 1393974913
- Adds PURCHASE_LICENCE and BANK_TRADE ApplicationTypes
- Multiple billing positions per application: registrationCosts + surveillanceCosts
- Introduces fields: registrationFeeRubric, surveillanceFeeRubric on ApplicationBilling
- Costs:
  - Bankedelmetalle: CHF 2500 (FeeRubric 531003330 — BANK_TRADE_FEES)
  - Ankaufsbewilligung: CHF 500 + CHF 2000 Aufsichtsabgabe (FeeRubric 531003332 — PURCHASE_MELTING_GOODS)
- Annual Grundabgabe: CHF 5000

### DFEA-3875 — Funktionalitäten zur Markenverwaltung

- Confluence: 933273509
- Manual deactivation by ZEMK
- New endpoint: `DELETE /ui-api/registrations/{id}`
- Cascade delete
- Min marks guard
- New EMPLOYEE_ACTION value in RegistrationChangeReason

## PI36 Features (planned)

### DFEA-4506 — Marken / Bewilligungen – Publikation eSHAB

- Confluence: 1397227486
- Publishes new registrations to the Swiss Official Gazette of Commerce (eSHAB) via SECO interface
- Affected registration types: all (RM, MM, IM, AM, CM, ML, IL, AL, PL, PR, TL)
- Business cases: Registrierung, Erneuerung, Änderung, Löschung
- Message elements: Markeninhaber, Adresse, Typ, Markennummer, Markenbild, Kontrollamt, etc.
- Integration with new SECO communication interface

### DFEA-3318 — Marken / Bewilligungen – Begleitdokumente Registrierung

- Confluence: 679357180
- Adds registration companion documents (Begleitdokumente) upload capability
- New button "Begleitdokument hochladen" for MA EMK in register-ui
- Redirects to input-scs upload view: `/prezius-input/views/registration-inputs?correlationId={correlationId}`
- Role-guarded: requires `prezius_@marklicence-registration_#update`
- Synchronizes RegistrationComment with Legacy EMK DB
- New RegistrationComment entity in register-scs

### DFEA-3319 — Marken / Bewilligung – Audit Prozesse Prezius

- Confluence: 679357212
- Introduces Audit-Case business object for audit processes
- Audit processes triggered by applications or planned by EMK
- Features: Audit overview, audit scheduling, document requests, evidence upload
- Role-specific views for EMK employees and business partners
- ePortal notifications for specific process events

### DFEA-4727 — EMK Marken / Bewilligungen – Dokumente im Audit-Prozess

- Confluence: 1590221245
- Extension of the audit-service (DFEA-3319) for document handling in the audit process
- Covers document upload, viewing, and management within audit cases

### DFEA-4756 — EMK - Marken / Bewilligungen – Attribute einer Marke bearbeiten, Gesuch Kollektivverantwortlichkeitsmarke, Erneuerung und Löschung Indiv. Schmelzbew.

- Confluence: 1651646241
- Three scope areas in one feature:
  1. **Mark attributes editing** (AK1.x + AK2.x): edit MarkFrames, MarkDescriptors, charactersCombination, numbersCombination
  2. **Collective responsibility mark application** (AK4.x): enable application process for Kollektivverantwortlichkeitsmarke
  3. **Individual melting licence renewal & deletion** (AK3.x): enable renewal and deletion for Individuelle Schmelzbewilligung
- Affected services: prezius-register-scs, prezius-register-ui, prezius-application-scs, prezius-application-ui
- **register-scs changes:**
  - New use case: UpdateMarkAttributesUseCase
  - New endpoint: `PUT /ui-api/mark-registrations/{registrationId}/attributes` (role: `prezius_@marklicence-registration_/#update`)
  - New public endpoints: `GET /public-api/mark-frames` and `GET /public-api/mark-descriptors` (same response as UI counterparts, needed by application-scs)
- **register-ui changes:**
  - New button "Merkmale anpassen" in RegistrationDetailView (only shown if ZEMK and type=MARK)
  - Modal to update mark attributes, calls GET /ui-api/mark-frames and /ui-api/mark-descriptors for dropdown options
- **application-scs / application-ui changes:**
  - During "Entscheid verfügen" → "Akzeptieren": show mark attribute entry form (Buchstaben, Zahlen, Merkmal, Rahmen)
  - On approval, transmit attributes to register-scs via event or public endpoint (AK1.2)
  - Affected application types: all mark/sign registration types (RM, CM, IM, MM, AM + their additional signs)
- **AK3 — Indiv. Schmelzbewilligung renewal/deletion:**
  - Enable renewal and deletion application for Individuelle Schmelzbewilligung from GP portal
  - Parent-child cascade: deactivating a licence deactivates all linked Individuelles Schmelzerzeichen
  - Min-marks guard: deactivation of a sign only possible if GP has more than one sign of that type
  - Billing: CHF 200 for renewal (licence + all linked signs)
  - Infobanner/progress table for renewal process (GP and MA views)
- **AK2.2 — Filter adjustment:** Merkmal and Rahmen filters become multi-select dropdowns in Prezius Info

## Architecture & Documentation Confluence URLs (space VSESYS1)

Base: `https://confluence.bit.admin.ch/spaces/VSESYS1/pages/`

- Use Cases (parent, with subpages per service): 892451972
- Domain Models: 887580024
- Common Value Objects: 982864901
- Status Transition Diagrams: 982865385
- Rollenmodell (Role Concept): 666094163
- Fachmodell + Glossar: 855951606
- Laufzeitsicht (Business Processes parent): 268100402
  - Business Processes - Hallmarking & Analysis Order (+ subpages)
  - Business Processes - Verantwortlichkeitsmarken & Bewilligungen (+ subpages)
  - Process with a technical view (+ subpages)
- Übersicht Gesuche (parent): 909889070
  - Verrechnungsprinzipien (billing principles)
  - Gesuchsprozesse (application processes)
- Gesuchsprozess für Marken und Bewilligungen: 1260600430