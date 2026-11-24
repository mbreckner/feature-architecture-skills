---
name: prezius-shared-types-full
description: "Full enum reference for prezius-common shared types: ControlOffice with numeric codes, complete FeeRubric table with materialNumbers and VAT rates, full DocumentType list (18 values), AnalysisType and AnalysisOption complete values, HallmarkingLocation/Type/Method, Category, GoodsType, RiskProfile, Invoicing. Load when the question requires exact enum codes, SAP material numbers, VAT rates, or the complete list of values for an enum."
---

# prezius-common — Full Shared Types Reference

_Stand: 03.06.2026 (aus altem Agent-File übernommen, ggf. veraltet, v3.25.0-SNAPSHOT)._

## RegistrationDetailType (sealed interface)

```
RegistrationDetailType (sealed) → permits MarkType, LicenceType, AgreementType
  Methods: getName(), getCode(), getType() → RegistrationType(MARK/LICENCE/AGREEMENT)
```

### MarkType

| Value | Code |
|---|---|
| RESPONSIBILITY_MARK | RM |
| MELTERS_MARK | MM |
| INDIVIDUAL_MELTERS_MARK | IM |
| ASSAYERS_MARK | AM |
| COLLECTIVE_RESPONSIBILITY_MARK | CM |

### LicenceType

| Value | Code |
|---|---|
| MELTERS_LICENCE | ML |
| INDIVIDUAL_MELTERS_LICENCE | IL |
| ASSAYER_LICENCE | AL |
| PURCHASE_LICENCE | PL |
| PURCHASE_REGISTRATION | PR |
| ADDITIONAL_LICENCE_FOR_TRADING_IN_BANKING | TL |

### AgreementType

| Value | Code |
|---|---|
| AGREEMENT_TYPE_ONE | CA |
| AGREEMENT_TYPE_TWO | HA |

## ControlOffice

| Value | Code |
|---|---|
| BAZG | 00 |
| ZEMK | 01 |
| BIEC | 02 |
| NOIC | 03 |
| VSGC | 04 |
| CFEC | 05 |
| GDPC | 06 |
| ZFHC | 07 |
| BASC | 08 |
| CDFC | 09 / NE |

## Tenant

- BAZG
- NE

## OrderType

- HALLMARKING
- ANALYSIS

## Metal

| Value | Code |
|---|---|
| GOLD | au |
| SILVER | ag |
| PLATINUM | pt |
| PALLADIUM | pd |

## OrderStatus

DRAFT, SENT, IN_PROGRESS, DONE, INVOICED, COMPLETED_WITHOUT_INVOICING, ABORTED

## HallmarkingLocation

- OFFICE
- CLIENT_AT_OFFICE
- CLIENT

## HallmarkingType

- SINGLE_SWISS
- SINGLE_INTERNATIONAL
- DOUBLE

## HallmarkingMethod

- MECHANICAL
- LASER

## Category

- NORMAL
- MIX
- MULTI

## GoodsType

- JEWELRY
- WATCH_CASE
- NO_CONTROL

## AnalysisType

- CONFORMITY_EVALUATION
- DETERMINATION_ON_SAMPLES
- DETERMINATION_ON_MELTING_POINT
- CONFORMITY_EVALUATION_COATING
- SAMPLES_FROM_HALLMARKING
- SAMPLES_FROM_OTHER_PROCESSES
- EXPERTISE_ON_FINISHED_GOODS
- DETERMINATION_COMPOSITION_WITH_LAYERS

## AnalysisOption

- FUSED_LEAD_PATH
- CLEAN_SOLUTION
- CONTAMINATED_SOLUTION
- OTHER_METHOD

## Invoicing

- SINGLE_BILL
- CLIENT_ACCOUNT

## RiskProfile

| Value | Code |
|---|---|
| LOW | 1 |
| MEDIUM | 2 |
| HIGH | 3 |
| NO_DATA | 4 |

## DocumentType (18 values)

Each entry: short identifier, two BBL template codes (or null), source list, isPubliclyVisible, isBusinessPartnerVisible, displayOrder.

| Value | Identifier | Template (DE/FR) | Template (IT/EN) | Source(s) | Description |
|---|---|---|---|---|---|
| INVOICE | invoice | null | PLRGK | INVOICE | |
| ADDITIONAL_INVOICE_DOCUMENTS | invoice | MBGDB | null | (none) | |
| COST_SUMMARY | costsummary | APKZB | APKZK | ANALYSIS_ORDER, HALLMARKING_ORDER | |
| HALLMARKING_IDENTIFICATION_DOCUMENT | identificationdocument | APBGB | APBGK | HALLMARKING_ORDER | |
| ANALYSIS_IDENTIFICATION_DOCUMENT | identificationdocument | ANBGB | ANBGK | ANALYSIS_ORDER | |
| CERTIFICATE_REPORT | report | APEAN | APEAN | HALLMARKING_POSITION | |
| COMPLAINT_PROTOCOL | complaint | APEBP | APEBP | HALLMARKING_POSITION | |
| IMAGE | image | APEQB | APEQB | HALLMARKING_POSITION | |
| MATERIAL_CERTIFICATE | certificate | APGMZ | APGMZ | HALLMARKING_POSITION | |
| DRAWING | drawing | APGPZ | APGPZ | HALLMARKING_POSITION | |
| ADDITIONAL_DOCUMENT | document | APGZD | APGZD | HALLMARKING_POSITION, ANALYSIS_POSITION | |
| TEST_REPORT | report | ANPBB | ANPBK | ANALYSIS_POSITION | |
| ANALYSIS_PROTOCOL | report | ANPBB | ANPBK | ANALYSIS_SERIES | |
| EXTRACT_OF_COMMERCIAL_REGISTER | application-document | MBGDB | null | REGISTRATION_APPLICATION | Handelsregisterauszug |
| PHYSICAL_MARK_IMAGE | application-document | MBGDB | null | REGISTRATION_APPLICATION | Foto des Stempelplättchens mit den Einschlägen |
| MARK_IMAGE | application-document | MBGDB | null | REGISTRATION_APPLICATION | schwarz-weisses Markenbild |
| APPLICATION_FORM | application-document | MBGDB | null | REGISTRATION_APPLICATION | Gesuchsformular |
| PROOFS_APPLICATION_FORM | application-document | MBGDB | null | REGISTRATION_APPLICATION | Nachweise für Gesuchsformular |

## DocumentSource

Each entry maps a source to a contextTypeId for BBL/Chartera templating.

| Value | contextTypeId |
|---|---|
| ANALYSIS_ORDER | PRVEP |
| ANALYSIS_POSITION | PRANP |
| HALLMARKING_ORDER | PRVEP |
| HALLMARKING_POSITION | PRAMP |
| ANALYSIS_SERIES | PRANP |
| INVOICE | PRVEP |
| REGISTRATION_APPLICATION | PRBMP |

## FeeRubric (with materialNumber and VAT%)

| Value | Material# | VAT | Description |
|---|---|---|---|
| HALLMARKING | 531000409 | 0.0 | Hallmarking services |
| ANALYSIS_AND_EXPERTISE_NO_VAT | 531000740 | 0.0 | Analysis without VAT |
| ANALYSIS_AND_EXPERTISE_WITH_VAT | 531000891 | 8.1 | Analysis with VAT |
| OTHER_SERVICES_NO_VAT | 531002200 | 0.0 | Other services no VAT |
| OTHER_SERVICES_WITH_VAT | 531002210 | 8.1 | Other services with VAT |
| SHIPPING_FEES_NO_VAT | 531003660 | 0.0 | Shipping no VAT |
| SHIPPING_FEES_WITH_VAT | 531003700 | 8.1 | Shipping with VAT |
| REGISTRATION_RENEWAL_MARK | 531000670 | 0.0 | Mark registration/renewal |
| REGISTRATION_RENEWAL_MELTERS_LICENCE | 531000672 | 0.0 | Melters licence reg/renewal |
| PROFESSIONAL_LICENSE_TRADER | 531000677 | 0.0 | Trader licence |
| BANK_TRADE_FEES | 531003330 | 0.0 | Bank trade fees |
| PURCHASE_MELTING_GOODS | 531003332 | 0.0 | Purchase melting goods |
| COURSE_FEES | 531002211 | 0.0 | Course fees |
| IMPORT_EXPORT_CONTROL | 531002230 | 0.0 | Import/export control |
| MARKET_SURVEILLANCE | 531002231 | 0.0 | Market surveillance |