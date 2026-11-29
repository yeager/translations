Source references checked for batch 134

- `app/core/core-enums.c`: `histogram-channel` labels (`Red`, `Green`, `Blue`, etc.).
- `app/widgets/widgets-enums.c`: histogram-scale labels (`Linear histogram`, `Logarithmic histogram`).
- `app/core/core-enums.c`: TRC labels (`Non-Linear`, `Perceptual`).
- `app/widgets/gimphistogrameditor.c`: channel selector, histogram scale menu, and TRC menu are built from these enum labels.
- `app/dialogs/dialogs-constructors.c`: histogram editor is the dockable Histogram dialog.

The source confirms that `Red` is the red histogram channel and that the icon placeholders precede the three TRC labels and the two histogram-scale labels. The documentation XML confirms the exact menu path and the Tab-menu button click sequence.
