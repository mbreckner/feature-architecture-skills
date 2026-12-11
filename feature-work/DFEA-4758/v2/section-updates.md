# DFEA-4758 v2 - Partial architecture updates

Apply these blocks independently to the architecture column captured at revision **440**. Do not replace the feature page or rewrite other sections.

Changed existing points: #1B, #2A, #2B, #2F, #3E, #3F, #4bB, #8A, #9. New subsections: #2I, #8D, #10C.

`#4bB` means subsection B of row 4b (Register UI).

## #1B

Replace only the supported-source list in the existing APPLICATION_CONTRACT declaration.

Replace:

```java
List.of(REGISTRATION_APPLICATION)
```

With:

```java
List.of(REGISTRATION_APPLICATION, REGISTRATION)
```

## #2A

Append before the existing B) heading; retain every existing domain-model paragraph.

```html
<p><strong>Business partner EMK group (AK2.2)</strong></p><ul><li>See the <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069428283/application+Domain+Model">Application domain model</a>.</li><li>Add non-nullable <code>ControlOfficeGroup controlOfficeGroup</code> to <code>BusinessPartner</code>, the local onboarded-business-partner projection. Values are <code>BAZG</code>, <code>NE</code> and <code>BOTH</code>; no entity rename or dependency on Order is required.</li><li>Existing rows start with <code>BOTH</code> and are resynchronized from Datahub as described in #2I.</li></ul>
```

## #2B

Insert the validation block before the existing start-conditions subsection, without changing its rules.

```html
<li><p><strong>Agreement office validation (AK2.2)</strong></p><ul><li>Validate the selected agreement office against the business partner's persisted <code>controlOfficeGroup</code>, using <code>ControlOffice.tenant</code>: BAZG and NE allow only their own tenant; BOTH allows both.</li><li>Keep the existing exclusion of BAZG/ZEMK and the renewal registration-tenant restriction. Reject an out-of-group office even when the request bypasses the UI. Mark/licence defaults and other creation rules remain unchanged.</li></ul></li>
```

## #2F

Append the existing StartOptions endpoint extension after the current endpoint list.

```html
<p><strong>Authorized business partner group (AK2.2)</strong></p><ul><li><code>GET /ui-api/application-start-options</code></li><li>Add <code>controlOfficeGroup</code> to the existing response object, with values <code>BAZG</code>, <code>NE</code> or <code>BOTH</code>. Extend the existing query/result to read the local business partner projection.</li><li>Return only the group of the GP identified by the existing authorization context. Keep <code>startOptions</code> and the employee-only BusinessPartner-list authorization unchanged. No ControlOffice endpoint is added.</li></ul>
```

## #2I

Add new I) after the existing H); do not renumber or rewrite earlier subsections.

```html
<p><strong>I) Extend <code>SynchronizeBusinessPartnersUseCase</code> (AK2.2)</strong></p><ul><li>See the <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069428283/application+Domain+Model">Application business partner model</a>; document the synchronization change under the existing <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812/application+-+use+cases">Application use-case catalog</a>.</li><li>Read <code>emkGroup</code> from the configured Datahub EMK role and map it as in Order: <code>F</code> to <code>BAZG</code>, <code>N</code> to <code>NE</code>, and other or missing group codes to <code>BOTH</code>. Retain existing EMK-role/onboarding eligibility.</li><li>Persist the group on single/all-partner synchronization and refresh it through the existing Datahub-created/updated handling. Resynchronize existing partners so known groups replace the migration default before using group-based selection. No Datahub or Kafka contract change is required.</li></ul>
```

## #3E

Insert before the unchanged deeplink-modal introduction, still within E).

```html
<p><strong>Office selection by GP group (AK2.2)</strong></p><ul><li>Read the GP's <code>controlOfficeGroup</code> from the existing StartOptions response and filter the existing OpenAPI office enum: BAZG shows BAZG offices, NE shows NE offices, and BOTH shows both. Keep BAZG/ZEMK excluded; the eligible BAZG list still includes BASC.</li><li>Use the identified GP's group, not the employee's tenant or a union of other partners. Wait for the group result and surface loading/API errors rather than temporarily treating them as BOTH.</li></ul>
```

## #3F

Append after the existing modal rules; keep preselection and hasOpenApplication wording untouched.

```html
<ul><li>Also apply the GP-group filter from #3E. For renewal/deletion entry, intersect it with the existing registration-tenant restriction. Retain a permitted preselection; an office outside the resulting list cannot be selected or submitted.</li></ul>
```

## #4bB

Append to B) Detail view for agreements, preserving its existing bullet.

```html
<ul><li>Reuse the existing document actions for agreements: EMK uses &quot;Dokumente verwalten&quot; to open Input with the registration ID and <code>registrationType=AGREEMENT</code>, where the approved contract copy is displayed and downloadable (#8D, #9).</li><li>GP retrieves external contract files through the existing Chartera Output dossier-group deeplink for <code>Registration.businessId</code>. Keep the intern/extern distinction from AK3.3; no new action, detail endpoint or Input permission for GP is introduced (AK3.4).</li></ul>
```

## #8A

Add this item to the first, BACKWARD-compatible event list in A).

```html
<li><a href="https://applicationplatform.ingress.nivel.bazg.admin.ch/docs/systems/prezius/system-architecture/building-block-view/events/prezius-registration-updated-event/">PreziusRegistrationUpdatedEvent</a> 1.3.0: consume for application-based agreement renewals with <code>changeType=RENEWAL</code> (#8D). This is a new Input consumer, not a new event version.</li>
```

## #8D

Add new D) after the existing C), leaving its locking/context logic verbatim.

```html
<p><strong>D) Copy final contract to the registration context (AK3.4)</strong></p><ul><li>Reuse <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/824685331/Create+context+and+documents">CreateContextAndDocumentsUseCase</a> and the existing file download/upload capabilities; add a document-copy use case without changing application or registration status.</li><li>For agreement registrations, copy on <code>PreziusRegistrationCreatedEvent</code> with <code>createdByApplicationId</code>, and on <code>PreziusRegistrationUpdatedEvent</code> only for <code>changeType=RENEWAL</code> with <code>updatedByApplicationId</code>. Reuse these existing references; do not enlarge event payloads.</li><li>Copy the approved <code>APPLICATION_CONTRACT</code> file set from <code>REGISTRATION_APPLICATION</code> to <code>REGISTRATION</code>, using the registration ID as target correlation ID. Keep the application originals, previous registration snapshots and additional registration documents untouched.</li><li>Persist the source files' <code>publishForBusinessPartner</code> choice and origin application/file identity so copying retains intern/extern. Missing classification must not be interpreted as external. Document this persistence change in the existing <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/921556330">Upload file use case</a>.</li><li>Make copies durable and idempotent with stable target identities across retries. Preserve source snapshot chronology so late older events cannot supersede a newer renewal. Unexpected missing contract content or failed external copies use the existing error/retry handling.</li><li>Keep copied contract documents locked/read-only, but do not confirm the whole registration context: subsequent renewals and additional documents must remain possible. Application-based source confirmation and the original archived documents remain unchanged.</li><li>Events without an originating application, such as imported registrations, retain normal context handling without manufacturing a contract.</li><li>After a successful copy, emit the existing <code>PreziusFileUploadedEvent</code> with source <code>REGISTRATION</code>, the registration correlation ID, copied file ID and retained publication choice. Only external copies go to Output through #10C; EMK reads either classification in Input through #9.</li></ul>
```

## #9

Append after the complete existing description. Do not rewrite the current agreement texts or intern/extern paragraph.

```html
<p><strong>Registration contract view (AK3.4)</strong></p><ul><li>Extend <code>RegistrationInputResolverService</code> and <code>RegistrationInputListComponent</code> for agreement registrations to retrieve and display the copied <code>APPLICATION_CONTRACT</code> alongside existing additional registration documents.</li><li>Use the existing <code>application-contract</code> read role and tenant authorization. Contract copies are view/download-only; do not offer upload, delete or reclassification of the approved snapshot.</li><li>Extend the return-navigation mapping with <code>AGREEMENT</code> and reuse the agreement detail route. The Register caller supplies the registration ID/type as described in #4bB.</li><li>Keep the existing application-upload intern/extern behavior unchanged. GP continues to use Chartera Output rather than the Input contract view.</li></ul>
```

## #10C

Add new C) after the existing B); preserve the current consumer/common-update sections.

```html
<p><strong>C) Extend <code>PublishFileForBusinessPartnerUseCase</code> (AK3.4)</strong></p><ul><li>See <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/824687259/Publish+file+for+Business+Partner">Publish file for Business Partner</a> and the <a href="https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1362023962/1+Overview+Chartera+Output+Documents">Output document overview</a>.</li><li>Use the existing file-upload contract already produced by Input and align the consumer/type mapping with its document source, publication flag and contract type. No new message version or payload fields are introduced.</li><li>Handle <code>APPLICATION_CONTRACT</code> files through the existing <code>PreziusFileUploadedEvent</code> publication flow. For registration copies, publish only when <code>publishForBusinessPartner=true</code>; internal files are not exposed to GP.</li><li>Reuse <code>GET /public-api/registrations/{registrationId}</code> to obtain registration metadata. Use the copied file ID as Output source identity and <code>Registration.businessId</code> as dossier-group correlation ID, matching Register's existing GP deeplink.</li><li>Enable the already-defined contract document code for file publication in the existing Output adapter/configuration. Retain existing authorization, language and notification behavior; do not regenerate the contract or introduce another publication pipeline.</li><li>Keep application-upload intern/extern publication and other document types unchanged. Reuse the documented generic publication capability where available; its presence in documentation is not proof that prerequisite implementation is complete in the inspected checkout.</li></ul>
```

## Approved table-format exception

The full HTML additionally normalizes FF? no/yes to No/Yes and moves #3's existing `(only C,D)` note into its description. This is formatting-only, not a functional section change.

When applying only the functional blocks above, leave the published FF cells as they are. If you also adopt the approved normalization, move the existing coverage annotation once; do not duplicate it or change flag coverage.

All existing paragraphs, headings, links and review markers remain verbatim. #9 only gains the block above. No other description section needs replacement.

If updating the diagram as well, attach the v2 draw.io source and use the actual uploaded attachment revision. Local v2 does not mean Confluence attachment revision 2.
