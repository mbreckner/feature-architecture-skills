# DFEA-4916 - Copy-ready v4 replacements

Baseline: approved v3. Replace only the six lettered blocks below and the listed dependent blocks, then remove the three detail sections listed at the end. No FA identifier is added or removed. The complete architecture-cell fragment is [DFEA-4916-architecture.html](DFEA-4916-architecture.html).

## #3A

```html
<p><strong>A) Extend the domain model</strong> (AK6.0, AK6.3, AK6.4, AK6.8) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/661648333" rel="nofollow">Billing domain model</a>, <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1198614792" rel="nofollow">Invoice status diagram</a></p>
          <ul>
            <li>Add <code>InvoiceStatus.DRAFT</code>, <code>BillableKind.AUDIT</code> and <code>BillingType.AUDIT</code>. DRAFT can be released to REQUESTED or physically deleted with its invoice items on source cancellation/deletion.</li>
            <li>Add <code>AuditBilling</code> for process-billed MANUAL audits: <code>billableId = auditCaseId</code>, <code>BigDecimal auditCosts</code> initially CHF 0, nullable <code>FeeRubric auditFeeRubric</code> selected by MA before release, and retained <code>legalBasis</code> from <code>PreziusAuditCaseCreatedEvent</code>.</li>
            <li>Persist the existing EMKG/GWG/AGREEMENT legal-basis values; MANUAL remains the subtype invariant, so do not store origin.</li>
            <li>Allowed audit fee rubrics by retained <code>legalBasis</code> (AK6.8):<ul>
              <li>EMKG: <code>REGISTRATION_RENEWAL_MELTERS_LICENCE</code> (531000672), <code>PROFESSIONAL_LICENSE_TRADER</code> (531000677), <code>PURCHASE_MELTING_GOODS</code> (531003332), <code>HALLMARKING</code> (531000409).</li>
              <li>GWG: <code>BANK_TRADE_FEES</code> (531003330) only.</li>
              <li>AGREEMENT: <code>HALLMARKING</code> (531000409) only, explicitly confirmed for this separate legal-basis value.</li>
            </ul></li>
            <li>An AUDIT draft starts with no selected rubric. Release requires a saved selection from its allowed list; do not assign an automatic default, including for singleton lists. Reuse the existing <code>FeeRubric</code> values.</li>
            <li>Only DRAFT invoices permit changes to <code>ApplicationBilling.registrationCosts</code> / <code>AuditBilling.auditCosts</code> and the AUDIT fee rubric. APPLICATION rubrics remain read-only. Recalculate VAT, item totals and invoice totals.</li>
            <li><code>paymentDueOn</code> is empty for DRAFT and set on release. Existing expiry/reminder processing therefore does not start for drafts. Paid cancellation remains CANCELED with the existing ZKP5 correction</li>
          </ul>

```

## #3C

```html
<p>
            <strong>C) Edit and release drafts</strong> (AK6.2, AK6.3, AK6.8, AK6.13)</p>
          <ul>
            <li data-uuid="a4ea4bcc-bcd2-439c-8b94-0cc938fcec11"><strong>New <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056957384/Update+draft+invoice+costs" rel="nofollow"><code>UpdateDraftInvoiceCostsUseCase</code></a> </strong> <br/>
              <ul>
                <li data-uuid="fd4ebb61-22b1-4ce0-b093-bb2f5711bcf6">See <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056957384/Update+draft+invoice+costs">documentation here</a></li>
                <li data-uuid="61501214-7bc0-4111-8408-89d9761ecef7">Endpoint: <code>PUT /ui-api/invoices/{invoiceId}/draft-positions</code> (new); request: <code>invoiceVersion</code> (optimistic locking) and <code>updatedPositions</code> [<code>positionId</code>, <code>costNoVat</code>, <code>feeRubric</code> for AUDIT]<ul>
                  <li data-uuid="acff9961-f3a9-4e17-ab5a-e06da813042f">only MA with role billing/update is authorized</li>
                  <li data-uuid="18298f79-989f-41a2-8fd1-7b763dc51ffd">same structure as the correction request (<em>GET /ui-api/invoices/{invoiceId}/<span class="code-keyword" style="color:var(--ds-text-accent-magenta,#943d73);"> <span style="color:var(--ds-text,#172b4d);">positions</span>)</span> </em>; no new positions</li>
                </ul>
                </li>
                <li data-uuid="9678b321-f744-4960-8a33-70bda3442c4b">Only for invoices in status DRAFT with <code>billableKind</code> APPLICATION or AUDIT; roles per AK6.13</li>
                <li data-uuid="a00ee65f-73be-473c-b639-27b6b1f07695">APPLICATION / AUDIT: exactly one position, whose <code>positionId</code> is the billing id; it replaces <code>registrationCosts</code> of <code>ApplicationBilling</code> / <code>auditCosts</code> of <code>AuditBilling</code>; the fee rubric is not used for matching. AUDIT also saves <code>auditFeeRubric</code>; APPLICATION keeps its rubric read-only and omits <code>feeRubric</code> from the request.</li>
                <li>For AUDIT, require <code>feeRubric</code> and validate it against the allowed list for the persisted <code>AuditBilling.legalBasis</code> (#3A). Reject missing or disallowed selections; do not trust client-supplied context or infer a rubric from application pricing. Save costs and rubric together under the existing <code>invoiceVersion</code> guard.</li>
                <li data-uuid="671186c0-98c5-4e30-8561-e378c9892997">Each billing type applies the change itself and recalculates VAT and totals of the invoice item and the invoice; other billing types reject the change (DRAFT exists only for APPLICATION / AUDIT), <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/661648333/billing+-+Domain+Model#billingDomainModel-Billing">see here</a>
                </li>
                <li data-uuid="932941df-2fe1-4998-a421-82ad1bbd0358">The edit dialog (#4 B) loads the position via <code>GET /ui-api/invoices/{invoiceId}/positions</code>, extended to DRAFT APPLICATION / AUDIT invoices: one position with <code>positionId</code> = billing id, fee rubric and cost without/with VAT. AUDIT additionally returns nullable <code>feeRubric</code> and <code>allowedFeeRubrics</code> from the retained legal basis; APPLICATION reads stay unchanged.</li>
              </ul>
            </li>
            <li data-uuid="13be68cf-a415-4641-a4f6-a7de6830e553">
              <strong>New <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056977662/Release+draft+invoice" rel="nofollow"><code>ReleaseDraftInvoiceUseCase</code></a> </strong> <br/>
              <ul>
                <li data-uuid="213e8b04-f401-4e4b-ac83-b062a2ae53f7">See <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056977662/Release+draft+invoice">documentation here</a>
                </li>
                <li>Endpoint: <code>POST /ui-api/invoices/{invoiceId}/release-transition</code> (new, analogous to the existing <code>cancel-transition</code>)<ul>
                  <li data-uuid="fa10b4eb-d7a5-4db2-b517-6c1dd9bb26a1">only MA with role billing/update is authorized</li>
                </ul>
                </li>
                <li>Only for invoices in status DRAFT; roles per AK6.13</li>
                <li>For AUDIT, revalidate the saved <code>auditFeeRubric</code> against the allowed list for its retained <code>legalBasis</code>. Missing context or missing/disallowed selection prevents release, SAP publication and invoice notification, even when the release endpoint is called directly. APPLICATION rubric handling stays unchanged.</li>
                <li>DRAFT → REQUESTED and sets <code>paymentDueOn</code> (30 days for agreements); payment period, reminders and expiry start from here (AK6.4)<ul>
                  <li data-uuid="dd9dd1da-8edd-4a72-9f98-a48af5ad0a4c">for calculation of <code>paymentDueOn</code> see <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056977662/Release+draft+invoice">"Payment due config</a>"</li>
                  <li data-uuid="caa8e877-dc5f-4126-882a-4fbe9b7843aa">depending on registrationDetailType for ApplicationBilling</li>
                  <li data-uuid="1586072e-faad-4d0b-b312-5a48ac644587">30 days for AuditBilling</li>
                  <li data-uuid="1e30809f-e32f-4439-b69e-ee0e893ead29">others are not supported</li>
                </ul>
                </li>
                <li>Publishes <code>PreziusInvoiceCreatedEvent</code> (#8 C) and, for BAZG offices, the existing SAP sales order command (<code>PublishCreateSalesOrderEventUseCase</code>); the business partner receives the existing invoice notification. For AUDIT, use the persisted selected rubric's material number; no automatic fallback or application-fee derivation.</li>
              </ul>
            </li>
          </ul>



```

## #3D

```html
<p>
            <strong style="letter-spacing: 0.0px;">D) New functionality: manual audit invoices</strong>
            <span style="letter-spacing: 0.0px;"> (AK5.9, AK6.8)</span>
          </p>
          <ul>
            <li data-uuid="2ac6170c-d027-4a5b-a63f-f6a209634bd2">
              <strong>New <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056946719/Create+invoice+item+for+auditCase" rel="nofollow"><code>CreateInvoiceItemForAuditUseCase</code></a> </strong> <ul>
              <li><a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056946719/Create+invoice+item+for+auditCase">see documentation here</a></li>
              <li>Consume new <code>PreziusAuditCaseCreatedEvent</code> (origin MANUAL)</li>
              <li>For new MANUAL audits across EMKG/GWG/AGREEMENT, retain the event's <code>legalBasis</code> in <code>AuditBilling</code>. Creation follows the existing flag/explicit activation and valid allowed-rubric configuration (#9A), not an already selected employee rubric.</li>
              <li>Create a DRAFT invoice with <code>AuditBilling</code> for the <code>businessPartnerId</code> and <code>controlOffice</code> of the event</li>
              <li><code>auditCosts</code> = 0 CHF</li>
              <li data-uuid="e78ce80c-eb1c-4608-bf4d-f771bb960b61"><span style="font-family: SFMono-Medium , SF Mono , Segoe UI Mono , Roboto Mono , Ubuntu Mono , Menlo , Courier , monospace;">auditFeeRubric </span>= <ac:emoticon ac:name="warning"/> initially unset; MA selects an allowed rubric in the cost-edit dialog before release (#3C/#4B).</li>
              <li>no publishing of <code>PajarCreateSalesOrderCommand nor NotificationCreateNotificationCommand</code></li>
            </ul>
            </li>
            <li data-uuid="ef20ce67-6574-47fb-aba6-7bff4877270b">Consume new <code>PreziusAuditCaseDeletedEvent</code> and <code>PreziusAuditCaseCanceledEvent</code>
              <ul>
                <li data-uuid="480eaadd-aa61-451f-a855-d9f54d54e24e">call existing <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089/Cancel+one+invoice">CancelOneInvoiceUseCase</a></li>
                <li data-uuid="480eaadd-aa61-451f-a855-d9f54d54e24e">use cases has to be extended: when invoiceStatus=DRAFT, then delete the invoice (instead of canceling it)</li>
              </ul>
            </li>
          </ul>

```

## #4B

```html
<p>
            <strong>B) Edit and release through the 3-dot menu</strong> (AK6.2, AK6.3, AK6.8)</p>
          <ul>
            <li>Actions only for DRAFT invoices and roles per AK6.13; there is no invoice detail view for agreement invoices</li>
            <li>"Rechnung bearbeiten":<ul>
              <li data-uuid="4da54227-79ee-4ee0-aa25-d5581cf5679d">opens the dialog "Rechnungspositionen korrigieren" in an edit-draft mode - single position with editable amount and required fee-rubric selection for AUDIT (APPLICATION rubric stays read-only), VAT and total recalculated, adding/removing positions hidden;</li>
              <li>For AUDIT, use <code>allowedFeeRubrics</code> from the positions response (#3C): four EMKG options, one GWG option and one AGREEMENT option (#3A). Reuse existing rubric labels. Require employee selection even for a singleton list; no automatic default.</li>
              <li data-uuid="c63a7449-2775-4b14-8c80-214112e4bc82">saves via endpoint <code>PUT /ui-api/invoices/{invoiceId}/draft-positions</code> (#3C)<ul>
                <li>only MA with role billing/update is authorized</li>
              </ul>
              </li>
            </ul>
            </li>
            <li>"Rechnung freigeben" (working label): confirmation dialog (existing confirmation dialog pattern with new texts)<ul>
              <li>For AUDIT, keep release unavailable until a valid rubric has been saved with the draft costs. The backend repeats this validation (#3C); APPLICATION action behavior stays unchanged.</li>
              <li data-uuid="b36c1eb7-2319-48dd-a7e8-e46718f07c41">releases the invoice via endpoint <code>POST /ui-api/invoices/{invoiceId}/release-transition</code> (#3C, DRAFT → REQUESTED)<ul>
                <li>only MA with role billing/update is authorized</li>
              </ul>
              </li>
            </ul>
            </li>
            <li>No manual "Entwurf löschen": drafts are only deleted on application cancellation or manual audit deletion/cancellation</li>
          </ul>

```

## #5A

```html
<p><strong>A) Persist invoice milestones</strong> (AK5.3, AK6.9) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936" rel="nofollow">Audit domain model</a></p>
          <p>Add nullable <code>AuditCase.invoiceReleasedAt</code> and <code>AuditCase.invoicePaidAt</code>, set from invoice events (#5F), without fabricated migration defaults. Payment information does not change audit status. No live billing lookup, invoice ID, existence flag or current invoice-status projection is required for the selected display.</p>
          <p>Accept asynchronous creation and optimistic DRAFT before either milestone. This also applies to older/billing-disabled cases: without historical replay or a later event, a presumed draft can remain indefinitely. This is milestone information, not proof that an invoice exists; the billing flag and explicit per-basis creation activation remain as described in #9A.</p>

```

## #9A

```html
<p><strong>A) Reuse <code>DFEA_4758_AGREEMENTS</code></strong></p>
          <ul>
            <li>Audit-ui interprets the flag only for the agreement-audit entry in #6A. Billing-service interprets it for automatic MANUAL-audit invoice creation in #3D, including EMKG/GWG entry points that are not agreement-gated.</li>
            <li>Automatic billing additionally requires an explicitly enabled legal basis with approved <code>allowedFeeRubrics</code> from #3A. Do not require an individual rubric to be selected at creation: missing/disallowed employee selection blocks release (#3C), not an otherwise enabled draft creation. Reject invalid enabled configuration; never silently choose another rubric.</li>
            <li>Before enabling automatic MANUAL-audit creation, deploy the retained legal-basis storage, AUDIT positions/edit/release support and the updated billing dialog. Keep existing APPLICATION request compatibility.</li>
            <li>Do not gate draft privacy, existing invoice reads, draft editing/release, cancellation/deletion cleanup. Turning off creation must not strand existing drafts/invoices.</li>
            <li>Active on deployment: compatible invoice-link visibility (#2), existing NE upload/payment behavior (#3F), and employee invoice milestones/source-reference links (#5G/#6C), including optimistic empty-link cases.</li>
          </ul>

```

## Dependent non-numbered blocks

Keep the existing draw.io and audit-event macros unchanged. The #3C macro below changes its body only; attachment and macro metadata stay verbatim.

### scope-note

```html
  <p><em>Part 2 of <a href="https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809" rel="nofollow">DFEA-4758</a>. Extend the existing services; no new microservice. Planned prerequisite scope is not a claim of implementation. Compared with v1, invoice information covers all process-billed audits and new manual audits can be billed across legal bases. B20 is resolved: MA selects an allowed audit fee rubric in the existing cost-edit dialog before releasing the invoice; no creation-time default.</em></p>

```

### retained-diagram-version-note

```html
  <p><em>Diagram update deferred: the existing draw.io/PNG is retained from v2 at the user's request. The table below defines v4; the drawing still shows the superseded billing lookup.</em></p>

```

### draft-api-introduction

```html
  <p>Only draft write paths are shown. Existing API security/error conventions remain; the ALVA-286 positions response gains the AUDIT selection fields described in #3C. No new reusable request schema is needed.</p>

```

### draft-openapi

```html
  <ac:structured-macro ac:name="code" ac:schema-version="1" ac:macro-id="95ffa35e-34fd-48b0-b950-6cb551d2c6c5">
    <ac:parameter ac:name="language">yaml</ac:parameter><ac:parameter ac:name="title">#3C - Draft update and release paths</ac:parameter><ac:parameter ac:name="collapse">true</ac:parameter>
    <ac:plain-text-body><![CDATA[paths:
  /ui-api/invoices/{invoiceId}/draft-positions:
    put:
      operationId: updateDraftInvoicePositions
      summary: Update the existing positions of a draft invoice
      description: >
        Employee billing/update is required for invoice.office.tenant.
        No business-partner-scoped access. DRAFT APPLICATION/AUDIT only.
        Exactly one position currently; positionId must be the billing id.
        No added/removed positions; invoiceVersion must match.
        AUDIT requires feeRubric from the allowed list for its retained legalBasis.
        APPLICATION omits feeRubric; its existing rubric is read-only.
      parameters:
        - name: invoiceId
          in: path
          required: true
          schema: {type: string, format: uuid}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              additionalProperties: false
              required: [invoiceVersion, updatedPositions]
              properties:
                invoiceVersion:
                  type: integer
                  format: int64
                  minimum: 0
                updatedPositions:
                  type: array
                  minItems: 1
                  items:
                    type: object
                    additionalProperties: false
                    required: [positionId, costNoVat]
                    properties:
                      positionId: {type: string, format: uuid}
                      costNoVat: {type: number, format: decimal, minimum: 0}
                      feeRubric:
                        type: string
                        description: Required for AUDIT; omitted for APPLICATION.
                        enum:
                          - REGISTRATION_RENEWAL_MELTERS_LICENCE
                          - PROFESSIONAL_LICENSE_TRADER
                          - PURCHASE_MELTING_GOODS
                          - HALLMARKING
                          - BANK_TRADE_FEES
      responses:
        '204': {description: Draft costs and audit rubric updated and totals recalculated}
        '400': {description: Invalid amount, position or audit fee-rubric input}
        '401': {description: Authentication required}
        '403': {description: Missing employee permission or invoice-tenant access}
        '404': {description: Invoice not found}
        '409': {description: Stale invoiceVersion or invoice not editable as a draft}
  /ui-api/invoices/{invoiceId}/release-transition:
    post:
      operationId: releaseDraftInvoice
      summary: Release the reviewed draft invoice
      description: >
        Employee billing/update is required for invoice.office.tenant.
        No business-partner-scoped access. DRAFT APPLICATION/AUDIT only.
        invoiceVersion must match the draft confirmed by the employee.
        AUDIT requires a saved allowed fee rubric and retained legalBasis.
        Missing context or missing/disallowed selection prevents release.
      parameters:
        - name: invoiceId
          in: path
          required: true
          schema: {type: string, format: uuid}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              additionalProperties: false
              required: [invoiceVersion]
              properties:
                invoiceVersion:
                  type: integer
                  format: int64
                  minimum: 0
      responses:
        '204': {description: Released to REQUESTED and payment period started}
        '400': {description: Invalid request}
        '401': {description: Authentication required}
        '403': {description: Missing employee permission or invoice-tenant access}
        '404': {description: Invoice not found}
        '409': {description: Stale invoiceVersion or draft not releasable, including missing context or missing/disallowed AUDIT rubric}
]]></ac:plain-text-body>
  </ac:structured-macro>
```

### documentation-reference

```html
    <li>Manually align the linked domain, use-case, input/config and status pages with these sections. In particular update the draft-cost input table to updatedPositions with AUDIT feeRubric, retained legalBasis and allowed-rubric/release guards, the initial-submission guard, the audit-invoice diagram's incorrect ApplicationBilling label, and the role/fee activation tables.</li>

```

## Remove detail sections

Delete the complete heading and content for each of these sections; do not
replace them with empty headings or placeholders:

- Open technical architecture points.
- Resolved business clarification and documentation (the approved-v3 heading
  was "Open business questions and accepted activation dependency").
- Acceptance-criteria mapping, including its whole table.

Keep the preceding "Dependencies and documentation" block and the closing
content-wrapper div. B20's rules remain in the numbered component descriptions
and decisions; normal draft/release validation and APPLICATION compatibility
are unchanged.
