#!/bin/bash
set -eu
cd "$(dirname "$0")"
root="$HOME/.cache/jasp-native-r-20261231/root"
base="$HOME/.cache/jasp-native-r-20261231/predictive-source"
export R_HOME="$root/usr/lib/R" R_LIBS_SITE="$root/usr/lib/R/site-library"
export R_SHARE_DIR="$root/usr/share/R/share" R_INCLUDE_DIR="$root/usr/share/R/include" R_DOC_DIR="$root/usr/share/R/doc"
export LD_LIBRARY_PATH="$root/usr/lib/R/lib"
"$R_HOME/bin/exec/R" --vanilla --slave -f extract.R
/usr/lib/qt6/bin/lupdate -locations none -extensions cpp,h,qml,cpp.in,h.in -recursive "$base" -ts "$base/qml-extracted.pot"
/usr/bin/msgattrib --no-location --no-obsolete "$base/qml-extracted.pot" -o "$base/qml-clean.pot"
echo "Extracted catalogs: $base"
