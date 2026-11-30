# TM review — Staff Alias

- Queried current Discourse core Crowdin strings directly. Core uses `viska`/`viskning` (“Växla viskning”, “privat viskning för moderatorer”); used `viskning` for the private staff-only post.
- Local `swedish-tm` has exact `Deleted User` → `Borttagen användare` examples; used as support for this new translation after checking the inline fallback context.
- User terminology preference applied: “plugin” translated as `insticksmodul`; the package identifier `discourse-staff-alias` remains unchanged.
- The first QA pass flagged compact `personalalias` compounds. Rephrased these as the clearer `det gemensamma aliaset` and `aliaskontot`; all changed entries were deleted and resubmitted, then verified.
