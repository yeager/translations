In `Language/en-US.yml`, the first nine category labels are assigned to semantic keys that do not match their values. The same keys in the OpenXcom base-game English catalog show the expected labels, so these appear to be shifted/misassigned source values rather than intentional wording changes.

| Key in Hardmode Expansion | Current value | Corresponding OpenXcom label |
| --- | --- | --- |
| `STR_XCOM_CRAFT_ARMAMENT` | `BRIEFINGS AND NEWS` | `X-COM CRAFT & ARMAMENT` |
| `STR_HEAVY_WEAPONS_PLATFORMS` | `BASE FACILITIES` | `HEAVY WEAPONS PLATFORMS` |
| `STR_WEAPONS_AND_EQUIPMENT` | `X-COM CRAFT & ARMAMENT` | `WEAPONS AND EQUIPMENT` |
| `STR_ALIEN_ARTIFACTS` | `HEAVY WEAPON PLATFORMS` | `ALIEN ARTIFACTS` |
| `STR_BASE_FACILITIES` | `WEAPONS AND EQUIPMENT` | `BASE FACILITIES` |
| `STR_ALIEN_LIFE_FORMS` | `ALIEN ARTIFACTS` | `ALIEN LIFE FORMS` |
| `STR_ALIEN_RESEARCH_UC` | `ALIEN LIFE FORMS` | `ALIEN RESEARCH` |
| `STR_UFO_COMPONENTS` | `ALIEN RESEARCH` | `UFO COMPONENTS` |
| `STR_UFOS` | `ALIEN UFOS & COMPONENTS` | `UFOs` |

The values are in [`Language/en-US.yml`, lines 5–13](https://github.com/hellrazor4223/hardmode-expansion/blob/master/Language/en-US.yml#L5-L13). For comparison, the corresponding keys in [OpenXcom's base English catalog](https://github.com/OpenXcom/OpenXcom/blob/master/bin/standard/xcom1/Language/en-US.yml) have the right-hand labels above.

Could you realign these English source values with their keys and sync the corrected source to Transifex? The current values are also in the live Transifex resource `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
