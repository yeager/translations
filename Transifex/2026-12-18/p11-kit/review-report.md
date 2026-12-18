# p11-kit Swedish review — 2026-12-18

Reviewed the current Transifex resource against p11-kit source revision `32db117e9fa3688916c176ca9f02fcc7c9b886de`. Its 305 strings are now all reviewed in Transifex: 284 had already been reviewed by the account, and the remaining 21 were line-reviewed and marked reviewed in this pass. The final API readback confirms all 305 targets match the reviewed catalog and all 305 carry `reviewed=true`.

Seven corrections were submitted and read back:

- `The data is too long` → `Datamängden är för lång`
- `The encrypted data is too long` → `Den krypterade datamängden är för lång`
- `The password or PIN is invalid` → `Lösenordet eller PIN-koden är fel`
- `The user's password or PIN is not set` → `Användaren saknar lösenord eller PIN-kod`
- `specify a module or tokens to remote` → `Ange en modul eller token som ska användas via fjärråtkomst`
- `couldn't parse pkcs11 rpc message` → `kunde inte tolka PKCS#11-RPC-meddelandet`
- `failed to duplicate child end of pipe` → `misslyckades med att duplicera underprocessens rörände`

The 284 pre-reviewed strings were not changed. The connected user is recorded as reviewer for sampled rows. All 21 newly reviewed targets and the seven edits are documented in the row ledger and readback files.

QA: l10n-lint 0 errors/0 warnings (11 informational boundary notices); svlang svengelska 0 findings; msgfmt validates 305 translated messages. svlang flags one spacing pattern in `%d != %d`; this is the required C comparison operator and remains unchanged. Hunspell flags were inspected; API names, code identifiers, placeholders and technical vocabulary were not added to the dictionary. One hundred ten exact terminology entries were checked in context. The terminology source contained the grammatical error `Data är för lång`; the canonical was corrected to `Datamängden är för lång`, exports were regenerated, and the tool change was pushed to `yeager/swedish-foss-terminology` main at commit `b5877a4`. Swedish TM was searched read-only for technical terms and was not changed.

The source contains a typo at `p11-kit/modules.c`: `C_GetFunctiontList`. The Swedish translation uses the actual function name `C_GetFunctionList`; the upstream source was not modified in this translation pass.

Release eligibility: p11-kit 0.26.5 was released on 2026-08-06, within 24 months.
