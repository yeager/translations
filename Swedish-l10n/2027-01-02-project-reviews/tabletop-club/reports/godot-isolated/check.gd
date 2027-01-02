extends SceneTree
func _init():
    var translation = load("res://sv.po")
    if translation == null or translation.get_locale() != "sv":
        printerr("Invalid Swedish Translation resource")
        quit(1)
        return
    TranslationServer.add_translation(translation)
    TranslationServer.set_locale("sv")
    var file = File.new()
    if file.open("res://probes.json", File.READ) != OK:
        quit(1)
        return
    var probes = parse_json(file.get_as_text())
    file.close()
    var messages = translation.get_message_list()
    for probe in probes:
        if not probe[0] in messages or TranslationServer.translate(probe[0]) != probe[1]:
            printerr("Translation mismatch: ", probe[0])
            quit(1)
            return
    if file.open("res://format-probes.json", File.READ) == OK:
        var formats = parse_json(file.get_as_text())
        file.close()
        for probe in formats:
            if TranslationServer.translate(probe[0]) % probe[1] != probe[2]:
                printerr("Formatting mismatch: ", probe[0])
                quit(1)
                return
        print("PASS: ", formats.size(), " formatted messages")
    print("PASS: ", probes.size(), " Swedish messages loaded and resolved exactly")
    quit(0)
