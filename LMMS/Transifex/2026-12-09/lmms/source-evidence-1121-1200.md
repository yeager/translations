# Källkodskontext – LMMS-rad 1121–1200

- Xpressive har vågformskontroller, panorering och relativ transponering.
- AudioFileProcessor anger Loopback point som en separat position i samplingen och erbjuder pendelslinga samt fortsatt uppspelning mellan noter.
- AutomationEditor arbetar med automationklipp, in-/utvärden för noder, kurvhandtag (tangenter), interpolering, kvantisering och hjälpnoter. Därför används `klipp`, `in-/utvärde` och `kurvhandtag` i stället för mönster-/tangent-betydelser.
- Källor: https://github.com/LMMS/lmms/blob/master/plugins/AudioFileProcessor/AudioFileProcessor.cpp, https://raw.githubusercontent.com/LMMS/lmms/master/plugins/AudioFileProcessor/AudioFileProcessorView.cpp och https://raw.githubusercontent.com/LMMS/lmms/master/src/gui/editors/AutomationEditor.cpp. Sökresultat för svensk Hermite-interpolering: https://odr.chalmers.se/server/api/core/bitstreams/950590c3-1337-4f83-85cd-fe6b89af4c47/content.
