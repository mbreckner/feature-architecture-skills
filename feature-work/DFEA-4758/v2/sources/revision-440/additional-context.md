# Supplementary requirements and confirmed planning choices

Captured for planning on 2026-12-10. The original user reference DFEA-3578 was
explicitly corrected to DFEA-4758 after the supplied Confluence URL and title
were verified. This is additional requirement evidence, not an approval to edit
repositories or generate an architecture version.

## User-supplied changes

> AK2.2 beschriebt, dass die EMK Group vom BusinessPartner geachtet werden muss. Diese Information gibt es aus dem Datahub, in order-scs holen wir uns das bereits (ControlOfficeGroup), das heisst im application-scs muss das auch für OnboardedBusinessPartner persistiert werden. Und dann muss beim Erstellen eines Gesuchs für Vereinbarungen, bei der Auswahl der ControlOffices, die Liste nach ControlOfficeGroup gefiltert werden. Ein GP mit BAZG darf nur BAZG COntrolOffices sehen, ein GP mit NE nur NE Offices. Ein GP mit BOTH darf alles sehen.

> "Wenn das Gesuch freigegeben wird, ist der Vertrag über die zugehörige Vereinbarung in prezius-register einsehbar (EMK kann diesen über "Dokumente verwalten" abrufen und im Input-scs anzeigen und herunterladen, GP wird auf Chartera Output gelenkt"

> Bitte zeige mir nur, welche Sections in der FA (zb #3b) geändert werden müssen. Aber davor gib mir Vorschläge zu beiden Themen, wie das gelöst werden sollte. Lass alle anderen Sections so bestehen, ändere nicht das Wording

The two business requirements are also present in the captured feature page
revision 440. The persistence and copy designs are supplementary context, not
existing FA wording. The classification clarification below resolves the
interaction between AK3.4 and the existing AK3.3 intern/extern rule.

## Confirmed choices

| Input | Exact selected value | Meaning |
|---|---|---|
| feature_key | DFEA-4758 | The supplied feature page is authoritative. |
| office_filter | ui-filter-backend-validation | Filter the existing enum in the UI and validate in the backend; no ControlOffice endpoint. |
| missing_group | order-compatible-both | Treat missing/unknown group values as BOTH explicitly. |
| contract_strategy | copy-snapshot | Registration-context copy; preserve originals and previous snapshots. |
| contract_visibility | preserve-internal-external | Keep intern/extern; GP sees only externally classified contracts in Output. |
| gp_group_api | start-options-response | Return the authorized GP's group through the existing StartOptions response; keep the employee BP list unchanged. |

No other FA wording changes, feature scope expansion, implementation, publication
or numbered architecture version was requested or approved.
