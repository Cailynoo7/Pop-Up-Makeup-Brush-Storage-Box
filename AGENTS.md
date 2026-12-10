# Project update version policy

The user requires synchronized project versions for every delivered update.

- The initial delivery was v1, including white colour on both boxes and the small-shell diagonal curved wave trial.
- Read the current version from product/version.json. At each subsequent user-requested delivered product update, increment once (v1 to v2, v2 to v3, and so on). Read-only questions do not increment the version. Do not increment for intermediate edits, previews, repairs or checks within the same user request.
- Keep product/version.json, product/requirements.json current_version, product/README.md title, project.manifest.json display name, and both design README titles on the same version.
- Synchronize any existing visible vN labels in CAD part labels and contract/BOM descriptions as well; use cad.edit for managed CAD source changes.
- Record the final verified CAD source revision of each design in product/version.json after an update. A version label is not a printability or manufacturing approval.
- Preserve both box variants unless the user asks otherwise. Keep small-box and large-box requirements scoped to their respective designs.
- Do not make a Git commit or tag just to advance the version; commit only when the user requests it.
