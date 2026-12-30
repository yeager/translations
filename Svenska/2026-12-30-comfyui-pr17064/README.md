# ComfyUI – svensk komplettering av PR 17064

PR https://github.com/Comfy-Org/ComfyUI_frontend/pull/17064 uppdaterades med commit 37ec25475e355dcaaeccf7b1b1cda518a004d02f. De tre svenska filerna återlästes och jämfördes byte för byte.

Inställningar fick 35 saknade värden och kommandon fick 6. Huvudkatalogen fick 150 korta värden från befintliga entydiga översättningar med identisk engelsk text samt en korrigerad kreditplural. Några återanvända uttryck justerades för sammanhanget. reused.json redovisar ursprungliga minnesträffar.

Kontrollen jämförde med engelskan i PR-grenens tidigare revision c139b6f1cdb83c6021d61df123e7e5cb0ab4ddcd. Källfilerna finns i source. För huvudfilen återstår 1 467 engelska nycklar utan svensk motsvarighet och 178 svenska extranycklar i denna revision. Inställningar och kommandon har inga saknade nycklar men har 5 respektive 1 extranycklar. PR-grenen låg också 80 commits efter upstream vid kontrollen. nodeDefs har inte granskats i denna omgång. Ingen fullständig lokal UI-körning gjordes.

Msgfmt och l10n-lint passerade på ändringarna. Svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Platshållare och pluralavgränsare jämfördes. PR är fortfarande öppen och rapporteras som blockerad av GitHub.
