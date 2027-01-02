extends SceneTree
func _init():
    var f = File.new()
    if f.open("res://probes.json", File.READ) != OK:
        quit(1)
        return
    var probes = parse_json(f.get_as_text())
    f.close()
    for probe in probes:
        var config = ConfigFile.new()
        if config.load(probe[0]) != OK or config.get_value(probe[1], probe[2], null) != probe[3]:
            printerr("Config mismatch: ", probe[0], " / ", probe[1], " / ", probe[2])
            quit(1)
            return
    print("PASS: ", probes.size(), " generated Swedish config values parsed and matched exactly")
    quit(0)
