# AgreementType.getByCode usage

Investigated on 2026-11-25 in response to B3.

The actual symbol is `AgreementType.getByCode(String)`, not
`Agreement.getByCode()`.

Search scope: `/home/markusbreckner/development/projects`, Java, Kotlin,
Groovy and Scala sources. Searched qualified calls, method references and
static imports, including wildcard static imports.

Only one caller was found:

`prezius-common/prezius-common-core/src/test/java/ch/admin/bazg/prezius/common/domain/register/AgreementTypeTest.java:17`

```java
final AgreementType result = AgreementType.getByCode(code);
```

The test currently checks `CA`, `HA`, an unknown value and null. The production
enum defines the method using a first-match search. No production caller was
found in the searched local sources; this is not a claim about consumers
outside the workspace or newer, unfetched revisions.

Positive-evidence baseline: `prezius-common` commit
`cfdb147252498c1e2a72bd80c189d55656490b23`, clean worktree, inspected without
fetching, pulling or switching branches. `RegistrationDetailType` declares
`getCode()` but does not call `getByCode()`.

Conclusion: no production consumer adaptation has been identified for this
method. Maintaining/removing the now-ambiguous helper and updating its tests
is implementation preparation for the agreed common-enum change, not a new
business decision or a diagram-generation blocker. No application or common
source code was changed.
