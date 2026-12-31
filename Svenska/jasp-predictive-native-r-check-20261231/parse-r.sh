#!/bin/bash
set -eu
root="$HOME/.cache/jasp-native-r-20261231/root"
export R_HOME="$root/usr/lib/R" R_LIBS_SITE="$root/usr/lib/R/site-library"
export R_SHARE_DIR="$root/usr/share/R/share" R_INCLUDE_DIR="$root/usr/share/R/include" R_DOC_DIR="$root/usr/share/R/doc"
export LD_LIBRARY_PATH="$root/usr/lib/R/lib"
"$R_HOME/bin/exec/R" --vanilla --slave -e 'p <- Sys.glob(path.expand("~/.cache/jasp-native-r-20261231/predictive-source/R/*.R")); stopifnot(length(p)==5L); for (f in p) { parse(file=f); cat(basename(f), "parsed\n") }'
