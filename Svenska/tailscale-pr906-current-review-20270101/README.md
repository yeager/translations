# Tailscale Android – aktuell granskning av PR 906

Granskningen gäller revision 6c8f7b9bc20a778a8c33b2b73f1d2f96a1a5e073. Alla 354 översättningsbara strängar och tre översättningsbara listor har svenska motsvarigheter. Antal och formatplatshållare matchar. Övriga källposter är markerade som ej översättningsbara.

Svlang, l10n-lint, hunspell-sv, swedish-tm, swedish-foss-terminology och msgfmt kördes. Lint gav 0 fel och 7 varningar. Flera gäller strängar som sätts samman med dynamiskt innehåll, bland annat prefix och suffix. Terminologi- och stavningsförslag kräver kontextuell bedömning.

## Leveranshinder

DCO och issuebot rapporterar fel. Två commits saknar Signed-off-by. [Ärende 22027](https://github.com/tailscale/tailscale/issues/22027) spårar uttryckligen svensk Android-lokalisering i huvudrepositoriet. Android-repositoriet har egna issues avstängda. Det är inte verifierat om issuebot accepterar en korsreferens till huvudrepositoriet.

Ingen historik skrevs om och inga signeringar lades till. En omskrivning av commit-historiken och DCO-attestering kräver separat hantering. CI och godkännande är ännu inte verifierade för denna revision.

Security note: Tailscale key-shaped values were redacted from archived review files after GitHub secret-scanning alert 3. Historical commits may still contain the value. The redacted files are no longer byte-identical to their source.
