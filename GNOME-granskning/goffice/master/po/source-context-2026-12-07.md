# GOffice source context, 2026-12-07

- Branch: master
- Upstream source commit: 3d9fd73c7b56652d5604c322d701b1f5e7f56e70
- goffice/canvas/goc-image.c, IMAGE_PROP_W and IMAGE_PROP_H: -1 selects the image's intrinsic dimensions; 0 makes the draw function return without drawing.
- goffice/canvas/goc-pixbuf.c, PIXBUF_PROP_W and PIXBUF_PROP_H: 0 width or height makes drawing return without drawing.
- plugins/reg_logfit/plugin.xml.in: “Log fit” names the logarithmic fitting curve; the formula in its longer label is unchanged.
