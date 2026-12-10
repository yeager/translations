## Problem

The help text for `Allow mouse capture toggle` in `src/core/pad.cc` currently reads:

> When enabled, pressing CTRL and ALT will toggle the setting above, raw input

The ending `the setting above, raw input` is ungrammatical and unclear. In context, the option lets CTRL+ALT toggle raw mouse input; `src/gui/gui.cc` implements this by toggling `isRawMouseMotionEnabled()`.

Suggested wording:

> When enabled, pressing CTRL+ALT will toggle raw mouse input.
