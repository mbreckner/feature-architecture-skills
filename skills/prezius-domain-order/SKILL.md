---
name: prezius-domain-order
description: "Detailed domain model for prezius-order-scs: Order hierarchy (HallmarkingOrder, AnalysisOrder), HallmarkingPosition and AnalysisPosition full fields, delivery and invoicing options, soft-delete semantics, feature flags. Load when the question requires field-level or position-level detail about order-scs beyond the agent's high-level overview."
---

# prezius-order-scs — Domain Model

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-order-scs._

## When to fetch the Confluence use case page

Confluence page (ID 666086092): https://confluence.bit.admin.ch/spaces/VSESYS1/pages/666086092/order-scs+-+Use+Cases

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler or order state transition
- User proposes a design change to order, position, or batch behavior and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview, flow, or which entities/positions exist
- The question is structural (entity hierarchy, OrderStatus transitions, event flow)
- The answer can come from the position field tables in this skill

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-666086092.md` first.

## Order Hierarchy (SINGLE_TABLE, discriminator=TYPE)

```
Order (abstract)
  id(UUID), businessId, type(OrderType), office(ControlOffice), businessPartnerId,
  intermediaryBusinessPartnerId, delivery(PICKUP/MAIL), invoicing(SINGLE_BILL/CLIENT_ACCOUNT),
  status(OrderStatus), previousStatus, creationDate, deletionDate(soft-delete)

├── HallmarkingOrder (disc: "HALLMARKING")
│     hallmarkingLocation, hallmarkingMethod, swissPunching, internationalPunching,
│     inTransit, riskProfile, certifiedMaterial,
│     hallmarkingPositions: List<HallmarkingPosition>
│
└── AnalysisOrder (disc: "ANALYSIS")
      analysisType, analysisOption, arbitraryAnalysisNeeded, au/ag/pd/pt(booleans),
      clientReference, parentHallmarkingPosition,
      analysisPositions: List<AnalysisPosition>
```

## HallmarkingPosition

Fields:
- id, number
- batchCount, pieceCount
- goodsType, metals, fineness, category
- responsibilityMark, tool
- deliveryStatus, deliveryCost
- formalExamDone, materialExamDone
- validationDone, complaintResolved
- hallmarkingDone
- certificate check fields

## AnalysisPosition

Fields:
- id, number, description
- analysisDone, analysisDoneTimestamp
- analysisSeriesId, protocolNumber, testReportNumber
- deliveryStatus, deliveryCost

## OrderStatus Transitions

See shared types in agent file. Status flow:
```
DRAFT → SENT → IN_PROGRESS → DONE → INVOICED → COMPLETED_WITHOUT_INVOICING | ABORTED
```

## Event Producers / Consumers

See agent's Event Flow Map. In short:
- **Produces:** PreziusOrder (Created/Deleted/MaterialSent/MaterialReceived/Sealed), PreziusBatch (Created/Modified/Cancelled)
- **Consumes:** PreziusFormalExam/MaterialExam/Validation/Complaint Updated, PreziusPositionHallmarkingDone, PreziusInvoicingFinished, PreziusFileUploaded