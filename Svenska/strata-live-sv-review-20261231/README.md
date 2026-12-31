# Strata – svenska texter för aktiv chatt och arbetsytor

180 texter i live-katalogen har översatts mot source-en.json. De omfattar bland annat begäranden, arbetsytans regler, modellcache och återställning av utkast. live.tsv innehåller nycklar och svenska texter. build.py kontrollerar att nycklar och numrerade formatmarkörer stämmer.

Msgfmt passerade. L10n-lint kontrollerade 180 poster med 0 fel och 0 varningar. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes som stöd. Träffar från ordlistor och minnen behöver bedömas i sammanhanget.

refs.json anger källrevisionerna. Detta är ett lokalt delutkast till [PR 10838](https://github.com/Niko1221/Strata/pull/10838). PR:en hade fortfarande konflikter vid senaste kontrollen. Utkastet har inte skickats till PR:en och täcker inte samtliga saknade texter.
