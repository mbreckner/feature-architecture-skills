---
name: prezius-domain-billing
description: "Detailed domain model for prezius-billing-scs: full Billing hierarchy (ApplicationBilling/HallmarkingBilling/AnalysisBilling/ManualBilling), all BillingPosition types, complete FeeRubric table with materialNumbers and VAT rates, InvoiceItem and Invoice entities, InvoiceStatus transitions, ApplicationBillingCalculationService cost lookup, PajarCreateSalesOrderCommandBuilder SAP mapping, hallmarking/analysis cost formulas, all handlers. Load this for any cost calculation, SAP mapping, FeeRubric, or billing-flow question."
---

# prezius-billing-scs — Domain Model

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet). Bei Unsicherheit Code prüfen unter ~/development/projects/prezius-billing-scs._

## When to fetch the Confluence use case page

Confluence page (ID 786624546): https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786624546/billing-scs+-+Use+Cases

Fetch only when at least one of these applies:
- User asks about exact business rules, validations, or side-effects of a specific handler ("was prüft CreateInvoiceItemForApplication genau", "welche Regeln gelten bei CancelSingleInvoice")
- User proposes a design change to billing behavior, cost calculation, or SAP mapping and asks for impact or evaluation
- This skill's content is insufficient to answer the question

Do NOT fetch when:
- User asks for an overview, flow, or which handlers exist
- The question is structural (entity hierarchy, FeeRubric lookup, InvoiceStatus transitions, event flow)
- The question can be answered from the FeeRubric table or cost formula tables in this skill

If unsure between fetching and answering from the skill: answer first, then offer "Soll ich die Confluence-Seite für mehr Details laden?"

Use the session caching rule: check `~/.copilot/session-state/<session-id>/files/confluence-786624546.md` first.

## Billing Hierarchy (SINGLE_TABLE, discriminator: BILLING_TYPE)

```
Billing (abstract)
  Fields: id(UUID), billingType, invoiceItem(@OneToOne), shippingCosts, packingCosts,
          totalCostNoVat, totalCostWithVat, vat(Vat @Embedded)
  Abstract: getBillingPositions() → List<BillingPosition>
  Derived: getTypeSpecificCosts() = totalCostNoVat − packingCosts − shippingCosts

├── ApplicationBilling (disc: "APPLICATION")
│     registrationDetailType: RegistrationDetailType
│     registrationCosts: BigDecimal
│     getBillingPositions() → empty list
│     ⚠ NO registrationFeeRubric yet (planned DFEA-4503 PI35)
│     ⚠ NO surveillanceCosts/surveillanceFeeRubric yet (planned DFEA-4503 PI35)
│
├── HallmarkingBilling (disc: "HALLMARKING_ORDER")
│     acceptanceCosts, onSiteControlHallmarkingCosts, onSiteTransferCosts,
│     transferCosts, complaintControlCosts, additionalContractCosts
│     hallmarkingPositions: List<HallmarkingBillingPosition>
│
├── AnalysisBilling (disc: "ANALYSIS_ORDER")
│     analysisType, analysisOption, arbitraryAnalysisNeeded, clientReference
│     metals: List<Metal>, analysisPositions: List<AnalysisBillingPosition>
│
└── ManualBilling (disc: "MANUAL")
      manualBillingPositions: List<ManualBillingPosition>
```

## BillingType / BillableKind

- **BillingType:** HALLMARKING_ORDER(ORDER), ANALYSIS_ORDER(ORDER), APPLICATION(APPLICATION), MANUAL(MANUAL)
- **BillableKind:** ORDER, APPLICATION, MANUAL

## BillingPosition Implementations

- **HallmarkingBillingPosition:** goodsType, category, metals, fineness, batchCount, pieceCount, hallmarkingMethod/Type, pricePerPiece, price
- **AnalysisBillingPosition:** positionId, positionNumber, description, price
- **ManualBillingPosition:** feeRubric(FeeRubric), positionNumber, costNoVat

## FeeRubric Enum

| Value | Material# | VAT |
|---|---|---|
| HALLMARKING | 531000409 | 0.0 |
| ANALYSIS_AND_EXPERTISE_NO_VAT | 531000740 | 0.0 |
| ANALYSIS_AND_EXPERTISE_WITH_VAT | 531000891 | 8.1 |
| OTHER_SERVICES_NO_VAT | 531002200 | 0.0 |
| OTHER_SERVICES_WITH_VAT | 531002210 | 8.1 |
| SHIPPING_FEES_NO_VAT | 531003660 | 0.0 |
| SHIPPING_FEES_WITH_VAT | 531003700 | 8.1 |
| REGISTRATION_RENEWAL_MARK | 531000670 | 0.0 |
| REGISTRATION_RENEWAL_MELTERS_LICENCE | 531000672 | 0.0 |
| PROFESSIONAL_LICENSE_TRADER | 531000677 | 0.0 |
| BANK_TRADE_FEES | 531003330 | 0.0 |
| PURCHASE_MELTING_GOODS | 531003332 | 0.0 |
| COURSE_FEES | 531002211 | 0.0 |
| IMPORT_EXPORT_CONTROL | 531002230 | 0.0 |
| MARKET_SURVEILLANCE | 531002231 | 0.0 |

## InvoiceItem

Fields: id(UUID), billableId(UUID), billableBusinessId, office(ControlOffice), businessPartnerId, intermediaryBusinessPartnerId, billing(Billing @OneToOne), createdAt, invoice(Invoice @ManyToOne)

## Invoice

Fields: id(UUID), businessId(generated), status(InvoiceStatus), billableKind(BillableKind), creationDate, office, businessPartnerId, intermediaryBusinessPartnerId, salesDocumentId, externalInvoiceId, externalInvoiceDocumentId, paymentTracking(KNOWN/UNKNOWN), sendPaymentReminder(boolean), paymentReminderSentAt(LocalDateTime), salesOrderCreatedAt, paidAt, canceledAt, cancelReason, paymentDueOn, version, sequenceNumber, invoiceItems(List)

---------------------------------------

## InvoiceStatus Transitions

```
REQUESTED → SALES_ORDER_CREATED | CANCELED
SALES_ORDER_CREATED → SALES_ORDER_CREATED | PAID | CANCELED
PAID → CANCELED
```

## PajarCreateSalesOrderCommandBuilder — SAP Mapping

- **Application:** hardcoded MATERIAL_RESPONSIBILITY_MARK (531000670). Refund: 531003102.
- **Hallmarking:** MATERIAL_HALLMARKING (531000409) for all cost components
- **Analysis:** MATERIAL_ANALYSIS_WITH/NO_VAT depending on CH/LI
- **Constants:** DOC_TYPE_INVOICE="ZKP0", DOC_TYPE_CORRECTION="ZKP5", SALES_ORG="KH00", CURRENCY="CHF"

## Billing Cost Formulas

### Hallmarking

| Type | Office | Rate |
|---|---|---|
| Single Mechanical | Office | 1.00 |
| Single Laser | Office | 3.00 |
| Double Mechanical | Office | 1.30 |
| Double Laser | Office | 3.80 |
| Single | Manufacturer | 0.80 |
| Double | Manufacturer | 1.10 |

- Acceptance: CHF 20 (<10 pieces at office)
- Transfer: CHF 270 flat
- Hourly: onSite/transfer/packing = 90/hr, complaint = 135/hr
- VAT: 8.1% for CH/LI

### Analysis

- Per-metal by type. Example CONFORMITY_EVALUATION: Au=80, Ag=55, Pd/Pt=170
- Options: FUSED_LEAD_PATH=300, CLEAN_SOLUTION=100, CONTAMINATED=300, OTHER=120
- Packing: 90/hr
- Hourly: 135
- Arbitrary analysis: 2x multiplier

## Key Handlers

| Handler | Purpose |
|---|---|
| CreateInvoiceItemForApplicationHandler | Creates billing for applications (skips DELETION) |
| CreateInvoiceItemForOrderHandler | Creates billing for orders |
| PublishCreateSalesOrderHandler | Publishes SAP sales order via builder |
| CancelSingleInvoiceHandler | Cancel invoice |
| MarkInvoiceAsPaidHandler | Mark paid |
| CreateMonthlyInvoicesHandler | Batch monthly invoices for orders |
