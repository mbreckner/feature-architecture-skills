# DFEA-4758 - FA v2 execution authorization

The user confirmed the scope choices recorded in the session plan and then
requested:

> Ok please execute the plan. Create a version 3 with those changes and explicitly show the changed sections (e.g. #2B) so I can partly update them. Remember what is written in the skill to not change wordings of sections that have no functional change

After being informed that the local history contains only v1 Draft and no v2,
the user selected:

> version_path=create-next-v2, existing_v2_path=

This changes the requested output number to the next local version **v2**.
v1 files remain untouched; the old Draft is superseded through the workflow.

The user separately approved the narrowly described output-format exception:

> ff_metadata_normalization=approve-ff-only

The authorized exception is FF? case normalization in all 16 published rows
and relocating #3's existing `(only C,D)` annotation into its description.
It authorizes no other nonfunctional description, heading, link, marker,
numbering or wording edits.

## Scope references

- D17: local group projection, UI enum filtering and backend validation;
  authorized-GP metadata through the existing StartOptions response.
- D18: approved contract copy in the registration context, keeping originals,
  prior snapshots and per-file classification.
- B7: other/missing EMK-group codes map to BOTH.
- B8: intern/extern remains; only external contract files go to GP Output.
- Existing changed FA points: #1B, #2A, #2B, #2F, #3E, #3F, #4bB, #8A, #9.
- Added points: #2I, #8D, #10C.
- #9 is append-only; all other existing descriptions remain verbatim.

Approval is for local FA artifacts, matching diagram/preview, exact change
history and a partial-update guide. It is not Confluence publication or
application-repository implementation.
