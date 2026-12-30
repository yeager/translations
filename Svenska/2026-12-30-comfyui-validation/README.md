# ComfyUI – slutkontroll av katalogerna

PR 17064 vid commit f1ef9b2521a6811df76a5ffb112c601566aecc0b, bas 498488625890f5ca49d122d58970c31519ca53e0.

Samtliga fyra svenska kataloger har samma bladnycklar som engelskan. Vue I18n-parsern hittade inga skillnader i namngivna eller numrerade platshållare där båda källtexterna kunde tolkas. 28 engelska nodtexter innehåller syntax som parsern inte kunde tolka. Svenska kataloger kompilerade utan fel i den separata kompilatorkontrollen. Visuell kontroll i den körande applikationen återstår.

check-placeholders.cjs läser exporterade kataloger från /tmp/comfy-{en,sv}-{main,settings,commands,nodeDefs}.json. NODE_MODULES_ROOT ska peka på en installation med @intlify/message-compiler. Rapporten finns i placeholders.json.

PR:en var öppen och mergeable men hade status changes requested. Inga öppna, aktuella inline-trådar hittades vid kontrollen. Underhållarnas godkännande återstår.
