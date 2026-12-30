# ComfyUI – projekt och startskärm

105 svenska texter för projekt och startskärm kompletterades i PR 17064. Commit e1543d9b6ef4b0747edcfce5e3e5f2ad09647e3f skickades till PR-grenen och huvudfilen återlästes byte för byte.

Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna. Svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Platshållare och pluralavgränsare matchar källtexten.

Detta bygger på föregående arkiv comfyui-sv-completion-20261230. I den äldre källrevisionen återstår 1 362 saknade huvudnycklar efter denna ändring. Upstream har dessutom ändrats och nodeDefs har inte granskats. Ingen fullständig UI-körning gjordes.
