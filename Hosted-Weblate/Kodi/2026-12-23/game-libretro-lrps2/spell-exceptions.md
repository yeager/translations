# Hunspell exceptions for game.libretro.lrps2

Hunspell `sv_SE` reported 192 unknown tokens. Review found no ordinary spelling error among the flagged tokens. They fall into these groups:

- Product, platform, game, renderer and library names: LRPS2, PCSX2, EyeToy, Konami Capture Eye, paraLLEl-GS, GameIndex, OpenGL, Vulkan, D3D11/12, VESA, Tekken, Tri-Ace, game titles, and developer identifiers.
- Hardware and emulator identifiers: PS2, EE, VU0/VU1, FPU, GS, IOP, DEV9, MTVU, CLUT, COP2, PCRTC, TFF/BFF, L1/R1/L3/R3, `arm64`, `LZSS`, `CHD`, and file/path values.
- Literal settings and technical values retained for runtime compatibility: SSAA mode names, `Native`, `ordered`, `Fastmem`, numeric resolution/FPS values, `DEV9hdd.*`, and the `cheats` directory name.
- Established graphics/game terms and compounds: sprite/sprites, dithering, blit-pass, avflätning, bildrutetiming, EE-cykelfrekvens, and compounds formed with platform names.

The full Hunspell output is in `hunspell-unknown.txt`. `svlang` returned a naturalness score of 10.0/10; its low-frequency terms are predominantly the same names, identifiers and technical values.
