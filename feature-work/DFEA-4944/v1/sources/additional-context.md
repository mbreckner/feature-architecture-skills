# DFEA-4944 - Additional context

## 2026-12-01 - Markus Breckner (feature architect) - clarifies treatment, does not override AKs

Original (German, condensed):

> The whole flow has to be included in the existing status transition model of
> AnalysisSeries in prezius-analysis-scs. So this has to be described as always.
> But all the other AK parts (A-F) should be described lightweighter. Es wird eine
> "Schattenarchitektur", das Fach will hier explizit dass die Entwickler, die das
> umsetzen werden eng im Austausch mit den Labormitarbeitern sein werden um dann
> z.B. die Spezifikation für die Anbindung mit Waagen während der Entwicklung zu
> definieren, und auch die genauen Flows/Screens zu definieren, wie genau das
> Benutzer- und Vorlagenmanagement geschehen soll etc. Es soll also sehr high
> level beschrieben werden (ausser AK Rubrik G soweit es geht, ich will genau
> formulieren ob es neuen Status gibt oder nicht).
> Erstmal eine erste Version ohne Diagramm, sodass ich es checken kann.

Interpretation for this workflow:

- **AK section G** and the mapping of the new lab flow (A, E, F) onto the
  `AnalysisSeries` status model are described at the usual DFEA-4758 level,
  stating explicitly which statuses/transitions are new and which are reused.
- **AK sections A-F** are described high level ("shadow architecture"): scope,
  owning component and boundaries only. Screens, flows, scale interface,
  user/template management details are specified by the developers together
  with the lab staff during implementation.
- First deliverable: assessment + draft architecture rows **without diagram**.

## 2026-12-01 16:16 - Markus Breckner - resolves B2/B3, does not override AKs

- B2: abort ("Löschen", AK.G2) is allowed for the PAMS profiles
  `dbgr_emk_experte` and `NE_emk_admin`.
- B3: the "Behalten für MVP?" table was deleted from the feature page by the
  user (page revision 46). All AKs A1-G8 remain in scope as written.
