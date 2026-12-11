# DFEA-4916 v3 - Exact partial-update blocks

Baseline: the user's registered edited v2. Replace only the named
subsections below; do not copy this Markdown wrapper into Confluence.
Unlisted sections remain verbatim. Existing draw.io/PNG are not updated.

Delete **#3H** (public lookup) and **#10B** (technical lookup client).
Do not renumber the remaining subsections.

## Add immediately before the component table

```html
<p><em>Diagram update deferred: the existing draw.io/PNG is retained from v2 at the user's request. The table below defines v3; the drawing still shows the superseded billing lookup.</em></p>
```

## Replace #1C

```html
<p><strong>C) Cancellation: publish on invoice expiry</strong> (AK6.1, AK6.4, AK6.7) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812" rel="nofollow">Application use cases</a></p>
          <ul><li><code>PreziusApplicationAcceptedEvent</code> and <code>PreziusApplicationCanceledEvent</code> are already published; billing creates the draft or deletes/cancels the invoice (#3B, #3E)</li>
            <li>In <code>CancelApplicationUseCase</code>, publish the existing <code>PreziusApplicationCanceledEvent</code> also after invoice expiry causes the transition to CANCELLED; remove the expiry-specific publication suppression.</li>
            <li>Keep the existing no-op for a system cancellation of an already CANCELLED application. The existing audit consumer cancels its audit case; billing handles the already-canceled invoice without another correction (#3E). No new cancellation event or audit invoice-expired consumer.</li>
          </ul>
```

## Replace #3E

```html
<p><strong>E) Adapt cancellation on <code>PreziusApplicationCanceledEvent</code> </strong> (AK6.7) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089" rel="nofollow">Cancel one invoice</a></p><ul><li data-uuid="a17317e4-3763-42b4-8f75-cd8153e9b21d">see <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089/Cancel+one+invoice">changes here</a></li><li data-uuid="d1dcaba2-46ca-4a79-9e12-28ab49642291">DRAFT → delete (#3A)</li><li>If Billing receives an automatic cancellation request and the related invoice is already CANCELED, log the request and finish successfully. Do not change or save the invoice, or create or publish another correction. Keep cancellation by invoice ID in the UI unchanged; repeating it there still returns an error.</li></ul>
```

## Replace #5A

```html
<p><strong>A) Persist invoice milestones</strong> (AK5.3, AK6.9) - <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936" rel="nofollow">Audit domain model</a></p>
          <p>Add nullable <code>AuditCase.invoiceReleasedAt</code> and <code>AuditCase.invoicePaidAt</code>, set from invoice events (#5F), without fabricated migration defaults. Payment information does not change audit status. No live billing lookup, invoice ID, existence flag or current invoice-status projection is required for the selected display.</p>
          <p>Accept asynchronous creation and optimistic DRAFT before either milestone. This also applies to older/billing-disabled cases: without historical replay or a later event, a presumed draft can remain indefinitely. This is milestone information, not proof that an invoice exists; the billing flag and per-basis fee-rubric activation block remain unchanged.</p>
```

## Replace #5F

```html
<p><strong>F) Consume invoice-created and invoice-paid events</strong> (AK5.3, AK5.8, AK6.9)</p>
          <ul>
            <li><strong>Use cases need to be defined</strong> for idempotent milestone updates from the new versions of <code>PreziusInvoiceCreatedEvent</code> and <code>PreziusInvoicePaidEvent</code> (#8B/#8C).</li>
            <li>Match AUDIT references by <code>auditCaseId</code> and APPLICATION references by <code>applicationId</code>; set <code>invoiceReleasedAt</code> / <code>invoicePaidAt</code> from the corresponding event time. Late release or duplicate events must not downgrade a paid display.</li>
            <li>Define reliable correlation/retry/replay when a relevant application invoice event precedes audit creation. Do not silently lose that update or create audits for unrelated application references. Final release-time mapping remains a technical preparation point.</li>
            <li>Keep the core audit details usable independently of the invoice-information read. Do not call billing for BP-only banner/progress reads, and do not expose financial draft data through their responses.</li>
            <li>Add no invoice-expired, invoice-canceled or draft-created reader in audit. Manual invoice expiry keeps the last milestone; application expiry propagates through the existing application-canceled consumer (#1C). Existing audit lifecycle events and consumers remain.</li>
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

## Replace #8B

```html
<p><strong>B) Add AUDIT to invoice billable-kind contracts</strong></p>
          <p>Use the next registered versions of <code>PreziusInvoicePaidEvent</code>, <code>PreziusInvoiceExpiredEvent</code> and <code>PreziusInvoiceDocumentUploadedEvent</code>. Application-scs updates its existing consumers; audit-scs adds an invoice-paid reader (#5F), but no invoice-expired or invoice-document-uploaded reader. Preserve the planned BACKWARD compatibility stage and update consumers before AUDIT publication.</p>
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
          <p>Deploy the new invoice-created producer contract before its new/updated readers, then complete every invoice and billing-created consumer update before enabling AUDIT publication (#8). In particular, billing-created is sent at draft creation, not release. Deploy Billing's handling of automatic cancellation requests for already CANCELED invoices before the application publishes cancellation on invoice expiry (#1C/#3E). Apply the PAMS scope correction before enabling draft mutations for affected users. No retroactive billing of old audit cases is implied by activation.</p>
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

### #10: replace only the Component cell

```html
<td>PAMS / authorization</td>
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
  <ul>
    <li><strong>Milestone timestamp mapping (#5A/#5F):</strong> finalize the invoice-created release-time field/metadata mapping and timestamp conventions. Use business event time, not processing time; the paid event already carries paidAt.</li>
    <li><strong>Early-event delivery (#5F):</strong> define reliable correlation/retry/replay when an application invoice event arrives before its audit. Do not silently drop relevant milestones or create audits for unrelated application references.</li>
    <li><strong>Event contracts and rollout (#8A-D, #9):</strong> complete and verify final Avro schemas/defaults, existing-message compatibility and consumer rollout. AUDIT billing-created is emitted at draft creation, so input/document readers must be ready before creation is enabled. This is technical validation, not another business decision.</li>
  </ul>
```

## Replace only these AK mapping rows

```html
<tr><td>AK5.3</td><td>#5A/#5F/#5G, #6B</td></tr>
<tr><td>AK5.8</td><td>#6C (optimistic source-reference link across legal bases)</td></tr>
<tr><td>AK6.4 / AK6.5</td><td>#1B/#1C, #3A/#3C</td></tr>
<tr><td>AK6.9</td><td>#5A/#5F/#5G</td></tr>
```
