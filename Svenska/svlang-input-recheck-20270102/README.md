# Swedish language check rerun

The previous svlang invocations for six targeted reviews supplied text on
stdin, which this CLI does not accept. The checks were rerun with --file.
The JSON files contain the actual results for the changed passages.

Hypha's four units with pending suggestions were also retrieved and checked.
Their current Swedish labels are understandable in context. No suggestion
was accepted without its proposed text being verified. The full catalog
has 42 lint warnings and no errors. These checks do not certify every unit.
