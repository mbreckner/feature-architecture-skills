# ALVA-402 - Versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-11-30 | [v1/sources/manifest.json](v1/sources/manifest.json) | Initial change description (no diagram/HTML); D1 A, D2 A, D3 B, D4 A; B1-B5 resolved<br/>In-place correction 1 (2026-11-30, user request): change detection in all synchronization paths; only non-empty -> different value counts; UID -> empty ignored<br/>In-place correction 2 (2026-11-30, user choice): `changeType` enum mirroring `RegistrationChangeType` on `PreziusRegistrationUpdatedEvent` v1.3.0 | 2026-11-30: user approved "create v1" after confirming D1-D4 and B1-B5 | Ready (text only; no render required) |
<!-- feature-work:versions:end -->

## Notes

Folder created manually: the workflow helper only supports `DFEA-<n>` keys, so no `state.json` or fingerprints exist for ALVA-402.
