# ComfyUI, tekniska nodtexter

35 svenska texter korrigerades i PR 17064. Flera verktygstips hade text från en annan inställning eller äldre modellgränser. Identiska engelska källtexter fick samma granskade översättning.

Alla 35 ändrade värden kompilerade med Vue I18n. PR-filen återlästes och jämfördes byte för byte. Lint gav noll fel och elva varningar om interpunktion och talformat. Svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Fullständig UI-körning har inte gjorts.
