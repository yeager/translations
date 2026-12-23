# Terminologi och stavningsundantag

## Terminologikällor

- `work-gnome-20261202/swedish-tm-main/sv-blender.tmx` i det lokala l10n-arkivet: exakt träff `Frame Rate` → `Bildfrekvens`; samma etablerade term används för bildfrekvens i Boom3.
- `work-gnome-20261202/swedish-tm-main/sv-weblate.tmx` i det lokala l10n-arkivet: `vertex shader` → `vertexshader`. Vertex och transform feedback är därför kvar som etablerade grafik-API-termer i beskrivningen av ARB-programnivåerna.
- Den lokala Flathub-TBX-filen innehåller nio poster men ingen direkt motsvarighet för renderer-, HDR- eller shadertermerna här. Inga osäkra träffar har importerats.
- Svensk Canon-kameradokumentation använder `knäpunkt` för *knee point* ([Canon XL2-handbok på svenska](https://files.canon-europe.com/files/soft24555/manual/XL2_CUG_SV.pdf)). Därför används `Knäpunkten` i kurvbeskrivningen. Den engelska kurvtermen *toe* är omskriven som `skuggdel` i stället för en bokstavlig `tå`.

## Hunspell-undantag

`hunspell-unknown-reviewed.txt` innehåller samtliga 211 ordformer som Hunspell inte känner igen. De granskades mot källtext och kod-/inställningskontext. De är inte automatiskt godkända av ordlistan; undantagen faller i dessa grupper:

- Numeriska upplösningar, färgdjup, format och inställningsvärden: exempelvis `1920x1080`, `10-bitarsbufferten`, `FP16`, `HDR10`, `Rec.2020` och `P3-D65`.
- Produktnamn, algoritmer och standarder: exempelvis `Doom`, `Resurrection`, `GeForce`, `ACES`, `AgX`, `Reinhard`, `Khronos`, `Narkowicz` och `Uchimura`.
- GPU-/ljud-API och identifikatorer som måste stå kvar: `ARB2`, `GLSL`, `OpenGL`, `Vulkan`, `HRTF`, `KEMAR-HRTF`, `cvar`, `glcore`, `d3xp`, `XRGB8888`, `scRGB` och `EXT_gpu_program_parameters`.
- Facktermer inom grafik och HDR: `albedo`, `dithering`, `halation`, `mipmappning`, `texel`, `vertexbuffertar` och `transform feedback`.
- Korrekt böjda eller sammansatta svenska fackord som saknas i standardordlistan: exempelvis `ljusinteraktionsgrupp`, `färgrymdskompression`, `flyttalsrenderingsmål`, `pappersvita`, `oskärnekärnan`, `Dimvolymer` och `skuggdel`.
- `of` förekommer endast i det oförändrade expansionstiteln `Resurrection of Evil`.

De faktiska språkfelen som upptäcktes under granskningen har rättats, bland annat den felaktiga översättningen av *firefly-compressed*, den grammatiskt trasiga meningen om sparfiler och ett osynligt mjukt bindestreck. `svlang skrivregler` hittade inga skrivregelfel.

## Verktygsanmärkningar

`svlang svengelska` markerar två medvetet bevarade grafik-API-termer: `vertex` i ARB vertexprogram och `transform feedback`. `l10n-lint` rapporterar en informativ sifferavvikelse för `0.002` → `0,002`; decimaltecknet har lokaliserats i löptext medan värdet är oförändrat. Två NVIDIA-programnamn är identiska med källan eftersom de är tekniska valvärden.
