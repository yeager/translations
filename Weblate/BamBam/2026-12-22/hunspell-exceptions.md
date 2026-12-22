# Hunspell exceptions reviewed — BamBam Swedish

`hunspell -d sv_SE -l` flagged names and technical tokens that must remain as written: BamBam/bambam and author names; file names and paths (`EXTENSIONS.md`, `50-dont-vt-switch.conf`, `startx`, `XDG_DATA_HOME`); command-line flags and keyboard labels; format names (GIF, JPEG, PNG, TIFF, WAV, OGG); Python/Pygame/PyYAML terms; and placeholder fragments such as `width`, `height`, `dx` and `Fx`.

The following Swedish compounds are valid but absent from the installed dictionary: `funktionstangentkombinationer`, `musspel`, and `tangentbordskladd`. `ljudpå` is a deliberate single-token in-game command: the source translator note requires commands to contain no spaces and be 4–9 characters so adults can type them and random key mashing is less likely to trigger them. The proper name and path spelling exceptions are kept verbatim.

No misspelling in ordinary Swedish prose was left unresolved.

Exact tokens returned by Hunspell for this file:

```text
--dark
--deterministic-sounds
--extension
--image
--mute
--sound
--sticky-mouse
--uppercase
--wayland-ok
-d
-m
-u
50-dont-vt-switch.conf
Bam
bambam
BamBam-session
bambams
Burch
dx
exec
EXTENSIONS.md
funktionstangentkombinationer
Fx
gt
height
ljudpå
lt
Marcin
message
musspel
OGG-filer
Owsiany
PNG-
pygame-teckensnitt
PyYAML
quit.
Spike
startx
tangentbords-
tangentbordskladd-
TIFF-filer
WAV-
width
XDG
```
