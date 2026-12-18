# Context review: ten existing MA Server targets left unchanged

Reviewed against the English strings and implementation at `music-assistant/server` revision `d3deb49f159f54ab5c810e5a89f4e445f8945325`. No content change was needed.

- **Squeezelite CLI ports**: the JSON-RPC port supplies cover art and track details (default 9000); the classic CLI/Telnet port supplies track details (default 9090). Setting either to 0 disables its optional service when no player uses it. Both Swedish descriptions retain each distinction.
- **AirPlay sync adjustment**: the value is milliseconds; positive values move playback earlier and negative values later. When a TV, receiver or amplifier adds latency, the delay is entered as a positive value. The Swedish text preserves both sign directions and the receiver case.
- **Sendspin legacy clients**: the option permits older clients without encryption, whose traffic is readable on the network; disabling it requires most clients to update, and the option is scheduled for removal. The Swedish warning preserves all three points.
- **AirPlay streaming mode**: Automatic remains the normal setting; other offered modes are device-supported alternatives for playback trouble. The Swedish description matches this behavior.
- **YouTube Music stream profile**: Stable is the proven default; Fast skips steps, is experimental, and users should switch back if tracks fail to start. Brand accounts always use Stable. All conditions are retained.
- **Common power, mute and volume controls**: the descriptions distinguish native player controls, protocol-based controls, Home Assistant entities and simulated controls. The Swedish text preserves when each option operates and the fake mute restore behavior.
- **Yandex Music “My Waves” hub**: `Mina vågor` is a direct, consistent rendering. Current source code builds a personal Waves hub containing the My Wave playlist, a Personal Waves category, Wave Modes and optional presets.

The ten entries pass l10n-lint with zero errors and zero warnings (one informational boundary-character finding only), gettext validation, svlang anglicism/writing-rule/consistency checks, and Hunspell after accepting product/protocol names. Naturalness score is 10/10. No exact source match was found in the canonical MA TMX.
