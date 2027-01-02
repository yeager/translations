# Cryptomator Hub Swedish review

Reviewed the current source and Swedish catalog on the branch of [PR 530](https://github.com/cryptomator/hub/pull/530), based on commit 48b3b57bf3dd33254fcd80dae68c8d5ecd21372a. The catalog lacked 62 English keys. The draft fills those and corrects the projected seat-limit warning. The full draft contains 694 keys. Proposals are also provided separately.

The project uses Crowdin for translations. These are local review proposals archived for that workflow. No translation was submitted to Crowdin or pushed to the PR.

l10n-lint checked 63 proposals with no errors or warnings. svlang found no writing-rule or anglicism hits. Hunspell flagged technical names and compounds for inspection. The terminology lookup returned 39 candidates. Review distinguished context-dependent matches from required terminology. Translation memory results are in tm.json. The draft preserves all numbered placeholders. Runtime UI was not tested.

## Follow-up

Rechecked the source at the unchanged PR head and manually compared the 63 proposed source/target pairs. The rollback warning now refers to “en av valvets ägare” and “problemet” for clearer Swedish. The complete draft matches all 694 English keys and has no named or positional placeholder differences. The pair-by-pair review is in reviewed-pairs.tsv. All focused checks were rerun, with zero l10n-lint errors or warnings. The terminology candidates still require contextual interpretation. The draft remains a local proposal for the Crowdin workflow and has not been submitted or approved there.
