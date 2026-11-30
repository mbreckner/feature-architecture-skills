# ALVA-402 - Manual documentation updates for v1

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #1C, #4 | [DFEA-4506 Publikation eSHAB](https://confluence.bit.admin.ch/spaces/EMK/pages/1397227486) (rev. 50) | Architecture table #1 (command schema) | Add `PreziusPublishRegistrationCommand_v1.1.0` with trigger `BUSINESS_PARTNER_CHANGE` |
| #1C | DFEA-4506 (rev. 50) | Architecture table #2 (producer triggers) | Add: DataHub business-partner update with relevant data change -> trigger `BUSINESS_PARTNER_CHANGE` per active registration (ALVA-402) |
| #1C | DFEA-4506 (rev. 50) | Business Case Mapping Table, row "(Future: CHANGE) / TRANSFER_OF_MARK / change" | Add row `BUSINESS_PARTNER_CHANGE` / any registration / `change` / "Änderung / Amendment"; keep `TRANSFER_OF_MARK` as future |
| #3A | [DFEA-3317 Zertifikate](https://confluence.bit.admin.ch/spaces/EMK/pages/679357136) (rev. 60) | Architecture table #1 (prezius-document-service) | Certificate is also created for `PreziusRegistrationUpdatedEvent` v1.3.0 with update reason `BUSINESS_PARTNER_CHANGE`; case "Änderung" + date; Fach-ID without application |
| #1B, #2A | [DFEA-3318 Begleitdokumente](https://confluence.bit.admin.ch/spaces/EMK/pages/679357180) (rev. 179) | Architecture table #1a B (outdated check) | Note that a relevant DataHub partner change updates `modifiedAt` of all active registrations of the partner, so the PDF summary (Infoblatt) is regenerated on the next opening |
| #1A, #1B | [Use Cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892451972) -> register-scs subpage for business-partner synchronization (not captured) | Use case flow | Add change detection, registration update, history entry, events and notification for the DataHub update path |
| #1B, #2A | [Domain Models](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/887580024) -> register (not captured) | `RegistrationChangeLog`, `RegistrationChangeTrigger` | New field "changed data categories" (`ADDRESS`, `NAME`, `LEGAL_FORM`, `UID`); new trigger value for the DataHub partner update |

The use-case and domain-model subpages were not captured; locate the register-scs subpages under the listed parents.
