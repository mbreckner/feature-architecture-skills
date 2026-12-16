# DFEA-4916 v3 - Exact partial-update blocks

Baseline: the user's registered edited v2. Replace only the named
subsections below; do not copy this Markdown wrapper into Confluence.
Unlisted sections remain verbatim. Existing draw.io/PNG are not updated.

Delete **#3H** (public lookup) and the complete **#10** row (#10A profiles and
#10B technical lookup client). Do not renumber the remaining rows/subsections.

## Add immediately before the component table

```html
<p><em>Diagram update deferred: the existing draw.io/PNG is retained from v2 at the user's request. The table below defines v3; the drawing still shows the superseded billing lookup.</em></p>
```

## Replace #1A

The three bullets are shortened without changing scope; the heading stays
verbatim.

```html
<p><strong>A) Consume <code>PreziusInvoiceCreatedEvent</code></strong> (AK6.6) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069428283" rel="nofollow">Application domain model</a></p>
          <ul>
            <li>New <code>MarkApplicationInvoiceAsRequestedUseCase</code>: set <code>invoiceReleasedAt</code> from the event for APPLICATION references (<code>billableId = applicationId</code>).</li>
            <li>Add nullable <code>Application.invoiceReleasedAt</code> to application details; no historical default.</li>
            <li>Use it for business-partner invoice links in draft-capable agreement applications (#2). Immediately released flows keep existing visibility without backfill.</li>
          </ul>
```

## Replace #1C

```html
<p><strong>C) Cancellation: publish on invoice expiry</strong> (AK6.1, AK6.4, AK6.7) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812" rel="nofollow">Application use cases</a></p>
          <ul><li><code>PreziusApplicationAcceptedEvent</code> and <code>PreziusApplicationCanceledEvent</code> are already published; billing creates the draft or deletes/cancels the invoice (#3B, #3E)</li>
            <li>In <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069422844/Cancel+application" rel="nofollow"><code>CancelApplicationUseCase</code></a>, publish the existing <code>PreziusApplicationCanceledEvent</code> also after invoice expiry causes the transition to CANCELLED; remove the expiry-specific publication suppression.</li>
            <li>Keep the existing no-op for a system cancellation of an already CANCELLED application. The existing audit consumer cancels its audit case; billing handles the already-canceled invoice without another correction (#3E). No new cancellation event or audit invoice-expired consumer.</li>
          </ul>
```

## Replace only the authorization bullets in #3C

Only replace `billing/read` with `billing/update` in these two bullets.
Keep all other #3C wording and markup unchanged.

```html
<li data-uuid="acff9961-f3a9-4e17-ab5a-e06da813042f">only MA with role billing/update is authorized</li>
<li data-uuid="fa10b4eb-d7a5-4db2-b517-6c1dd9bb26a1">only MA with role billing/update is authorized</li>
```

## Replace #3E

```html
<p><strong>E) Adapt cancellation on <code>PreziusApplicationCanceledEvent</code> </strong> (AK6.7) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089" rel="nofollow">Cancel one invoice</a></p><ul><li data-uuid="a17317e4-3763-42b4-8f75-cd8153e9b21d">see <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089/Cancel+one+invoice">changes here</a></li><li data-uuid="d1dcaba2-46ca-4a79-9e12-28ab49642291">DRAFT → delete (#3A)</li><li>If an invoice is already CANCELED when Billing receives a cancellation request, whether by invoice ID from the UI or automatically from another service, log the request and finish successfully. Do not change or save the invoice, or create or publish another correction. Missing invoices, other invalid states, authorization failures and concurrency errors still return errors.</li></ul>
```

## Replace #4B

```html
<p>
            <strong>B) Edit and release through the 3-dot menu</strong> (AK6.2, AK6.3)</p>
          <ul>
            <li>Actions only for DRAFT invoices and roles per AK6.13; there is no invoice detail view for agreement invoices</li>
            <li>"Rechnung bearbeiten":<ul>
              <li data-uuid="4da54227-79ee-4ee0-aa25-d5581cf5679d">opens the dialog "Rechnungspositionen korrigieren" in an edit-draft mode - single position with read-only fee rubric, editable amount, VAT and total recalculated, adding/removing positions hidden;</li>
              <li data-uuid="c63a7449-2775-4b14-8c80-214112e4bc82">saves via endpoint <code>PUT /ui-api/invoices/{invoiceId}/draft-positions</code> (#3C)<ul>
                <li>only MA with role billing/update is authorized</li>
              </ul>
              </li>
            </ul>
            </li>
            <li>"Rechnung freigeben" (working label): confirmation dialog (existing confirmation dialog pattern with new texts)<ul>
              <li data-uuid="b36c1eb7-2319-48dd-a7e8-e46718f07c41">releases the invoice via endpoint <code>POST /ui-api/invoices/{invoiceId}/release-transition</code> (#3C, DRAFT → REQUESTED)<ul>
                <li>only MA with role billing/update is authorized</li>
              </ul>
              </li>
            </ul>
            </li>
            <li>No manual "Entwurf löschen": drafts are only deleted on application cancellation or manual audit deletion/cancellation</li>
          </ul>
```

## Replace #4C

```html
<p><strong>C) Expand invoices and link to their source</strong> (AK6.6)</p>
          <ul>
            <li>Allow APPLICATION and AUDIT invoice rows to expand.</li>
            <li>In the expanded row, link the business reference to the application or audit detail view using <code>billableId</code>.</li>
            <li>Keep the invoice-document link separate; no new invoice detail view.</li>
          </ul>
```

## Replace #5A

```html
<p><strong>A) Persist invoice milestones</strong> (AK5.3, AK6.9) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936" rel="nofollow">Audit domain model</a></p>
          <p>Add nullable <code>AuditCase.invoiceReleasedAt</code> and <code>AuditCase.invoicePaidAt</code>, set from invoice events (#5F), without fabricated migration defaults. Payment information does not change audit status. No live billing lookup, invoice ID, existence flag or current invoice-status projection is required for the selected display.</p>
          <p>Accept asynchronous creation and optimistic DRAFT before either milestone. This also applies to older/billing-disabled cases: without historical replay or a later event, a presumed draft can remain indefinitely. This is milestone information, not proof that an invoice exists; the billing flag and per-basis fee-rubric activation block remain unchanged.</p>
```

## Replace #5F

```html
<p><strong><strong><ac:emoticon ac:name="warning"/>  </strong>F) Consume <code>PreziusInvoiceCreatedEvent</code> and <code>PreziusInvoicePaidEvent</code> </strong> (AK5.3, AK6.9)</p>
          <ul>
            <li>New consumers (new event versions, #8B/C); repeated events must not change the result.</li>
            <li><code>billableKind</code> AUDIT: match <code>billableId</code> to <code>auditCaseId</code> (manual audits).</li>
            <li><code>billableKind</code> APPLICATION: match related audit cases by <code>applicationId</code>.</li>
            <li>If the expected audit case does not yet exist, throw an exception and use the existing error-handling-service retry.</li>
            <li>Set <code>invoiceReleasedAt</code> from <code>identity.created</code> (#8C) and <code>invoicePaidAt</code> from <code>payload.paidAt</code>. Use business event time, not processing time; audit status does not change, and do not expose these fields in business-partner responses.</li>
          </ul>
```

## Replace #5G

```html
<p><strong>G) Modify <code>ResolveInfoBannerUseCase</code></strong> (AK5.3) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1616382743" rel="nofollow">Resolve Audit Infobanner</a></p>
          <p>For employees, across legal bases, append one milestone banner: <code>invoicePaidAt</code> set means INVOICE_PAID; otherwise <code>invoiceReleasedAt</code> set means INVOICE_RELEASED; otherwise show optimistic INVOICE_DRAFT. Preserve existing audit banners. When <code>AuditCase.status = CANCELED</code>, suppress these three invoice banners, not the invoice link. Manual invoice expiry while the audit remains open keeps the timestamp-derived banner. Business-partner banner behavior stays unchanged.</p>
```

## Replace #6C

```html
<p>
            <strong> <strong> <ac:emoticon ac:name="question"/> </strong>C) Invoice deeplink in audit details</strong> (AK5.8)</p>
          <ul>
            <li data-uuid="f16d9946-7662-4e00-aaf2-b48493ab3995">For EMK employees, across legal bases and both audit origins</li>
            <li data-uuid="76455403-a2b9-463c-89ff-a3fdfbb7dc1b">Deeplink to <span style="color:var(--ds-text,#172b4d);"> </span> <em style="text-align: left;"> <code>/prezius-billing/views/invoices?....</code> </em></li>
            <li>Application audit: <code>billableKind=APPLICATION&amp;billableId=&lt;applicationId&gt;</code> (invoice of the application)</li>
            <li>Manual audit: <code>billableKind=AUDIT&amp;billableId=&lt;auditCaseId&gt;</code>
            </li>
            <li>Keep the link without checking invoice existence, including on canceled audits and after manual invoice expiry. A delayed, older or billing-disabled case may lead to an empty invoice overview. Standalone MANUAL invoices remain unrelated.</li>
          </ul>
```

## Replace #7aB

```html
<p><strong>B) Consume AUDIT billing-created messages</strong></p><p>Update the billing-created event dependency to the version supporting AUDIT (#8D). Keep the existing MANUAL-only check unchanged; AUDIT creates no document context.</p>
```

## Replace #8B

```html
<p><strong>B) Add AUDIT to invoice billable-kind contracts</strong></p>
          <p>Use the next registered versions of <code>PreziusInvoicePaidEvent</code>, <code>PreziusInvoiceExpiredEvent</code> and <code>PreziusInvoiceDocumentUploadedEvent</code>. Application-scs updates its existing consumers; audit-scs adds an invoice-paid reader (#5F), but no invoice-expired or invoice-document-uploaded reader. Preserve the planned BACKWARD compatibility stage and update consumers before AUDIT publication.</p>
```

## Replace #8C

Only the release-time bullet is added; the existing heading and bullets stay
verbatim.

```html
<p>
            <strong>C) Extend <code>PreziusInvoiceCreatedEvent</code> 1.x</strong>
          </p>
          <ul>
            <li>Add <code>billableReferences</code> (<code>billableId</code>, <code>billableKind</code> incl. AUDIT), same structure as <code>PreziusInvoicePaidEvent</code>; for DRAFT invoices published on release (#3 C)</li>
            <li>Use <code>identity.created</code> as the release time: set it when the invoice changes from DRAFT to REQUESTED or is created directly in REQUESTED, not when the draft was created. Application (#1A) and Audit (#5F) use this timestamp unchanged on retry/replay.</li>
            <li>compatibilityMode FORWARD (new field, as in 1.3.0/1.5.0): billing updates first, then the existing consumer input-scs (#7a); application-scs (#1 A) and audit-scs (#5 F) start directly with 1.x</li>
          </ul>
```

## Replace #8D

```html
<p><strong>D) Carry BillingType.AUDIT in <code>PreziusBillingCreatedEvent</code></strong></p>
          <p>Add AUDIT to <code>BillingType</code> in a new version of <code>PreziusBillingCreatedEvent</code>. Update existing readers before publishing AUDIT messages, including at draft creation.</p>
```

## Replace #9A

```html
<p><strong>A) Reuse <code>DFEA_4758_AGREEMENTS</code></strong></p>
          <ul>
            <li>Audit-ui interprets the flag only for the agreement-audit entry in #6A. Billing-service interprets it for automatic MANUAL-audit invoice creation in #3D, including EMKG/GWG entry points that are not agreement-gated.</li>
            <li>Automatic billing additionally requires an explicitly enabled legal-basis mapping with a business-approved fee rubric. Unresolved mappings remain disabled even when the flag is on. Reject invalid enabled configuration; never silently choose another rubric.</li>
            <li>Do not gate draft privacy, existing invoice reads, draft editing/release, cancellation/deletion cleanup. Turning off creation must not strand existing drafts/invoices.</li>
            <li>Active on deployment: compatible invoice-link visibility (#2), existing NE upload/payment behavior (#3F), and employee invoice milestones/source-reference links (#5G/#6C), including optimistic empty-link cases.</li>
          </ul>
```

## Replace #9B

```html
<p><strong>B) Deployment dependencies</strong></p>
          <p>Deploy the new invoice-created producer contract before its new/updated readers, then complete every invoice and billing-created consumer update before enabling AUDIT publication (#8). In particular, billing-created is sent at draft creation, not release. Deploy Billing's handling of automatic cancellation requests for already CANCELED invoices before the application publishes cancellation on invoice expiry (#1C/#3E). No retroactive billing of old audit cases is implied by activation.</p>
```

## Replace #11A

```html
<p><strong>A) Consume AUDIT billing-created messages</strong></p><p>Update to the new <code>PreziusBillingCreatedEvent</code> version and ignore messages with <code>billingType = AUDIT</code>.</p>
```

## Component-cell replacements

### #3: replace only the Component cell

```html
<td><code>prezius-billing-service</code><br />Domain / use cases</td>
```

### #5: replace only the Component cell

```html
<td><code>prezius-audit-service</code><br />Domain / use cases</td>
```

## Replace detail section: Dependencies and documentation

```html
<h3>Dependencies and documentation</h3>
  <ul>
    <li>DFEA-4758 (Part 1) is the planned baseline (agreement applications, audits, billing costs, deeplink parameters, DFEA_4758_AGREEMENTS).</li>
    <li>Prepare the audit milestone update use cases, release-time mapping and reliable early-event delivery (#5F/#8C) before implementation. No new public billing lookup or audit API is introduced.</li>
    <li>Manually align the linked domain, use-case, input/config and status pages with these sections. In particular update the draft-cost input table to updatedPositions, the initial-submission guard, the audit-invoice diagram's incorrect ApplicationBilling label, and the role/fee activation tables.</li>
  </ul>
```

## Replace detail section: Open technical architecture points

```html
<h3>Open technical architecture points</h3>
  <p>No open technical architecture points.</p>
```

## Replace only these AK mapping rows

```html
<tr><td>AK5.3</td><td>#5A/#5F/#5G, #6B</td></tr>
<tr><td>AK5.8</td><td>#6C (optimistic source-reference link across legal bases)</td></tr>
<tr><td>AK6.4 / AK6.5</td><td>#1B/#1C, #3A/#3C</td></tr>
<tr><td>AK6.9</td><td>#5A/#5F/#5G</td></tr>
<tr><td>AK6.2 / AK6.3</td><td>#3A/#3C, #4B</td></tr>
<tr><td>AK6.13</td><td>#3C/#3G, #4B</td></tr>
```
