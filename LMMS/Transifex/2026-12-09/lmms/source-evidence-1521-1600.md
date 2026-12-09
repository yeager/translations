# Källkodskontext – LMMS-rad 1521–1600

- ExportProjectDialog erbjuder 16/24-bitars heltal, 32-bitars flyttal, mono/stereo och renderingsförlopp.
- FileBrowserTreeWidget öppnar ljudfiler i instrument-/sample-spår och använder systemens filhanterare.
- FlangerControlsDialog har delay, LFO, feedback och brus. Feedback är återkoppling i effektens signalväg.
- FreeBoy simulerar Game Boy APU. `Sweep rate shift amount` är en mängd för bitförskjutning av svephastigheten; `Wave pattern duty cycle` är pulskvot.
- Källa: https://github.com/LMMS/lmms/blob/master/plugins/FreeBoy/FreeBoy.cpp och https://github.com/LMMS/lmms/tree/master/src/gui.
