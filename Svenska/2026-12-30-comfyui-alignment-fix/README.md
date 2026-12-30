# ComfyUI, felkopplade nodtips

En statistisk jämförelse av engelska och svenska ordpar användes för att prioritera misstänkta texter. Poängen är en sökhjälp och bevisar inte översättningsfel. Källtexterna jämfördes sedan med de svenska värdena.

118 texter korrigerades i PR 17064. Flera tips beskrev andra fält. Identiska engelska källtexter fick samma översättning. Ändrade värden kompilerade med Vue I18n och PR-filen återlästes byte för byte.

L10n-lint gav noll fel och tio varningar. Svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Fullständig UI-körning har inte gjorts. Den statistiska rankningen kan missa fel och ge falska träffar.
