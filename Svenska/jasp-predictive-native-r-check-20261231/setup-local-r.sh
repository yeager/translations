#!/bin/bash
set -eu
base="$HOME/.cache/jasp-native-r-20261231"
mkdir -p "$base/debs" "$base/root"
cd "$base/debs"
packages=$(apt-get -s --no-install-recommends install r-cran-testthat | awk '/^Inst r-cran-/{print $2}')
apt-get download r-base-core $packages
for deb in ./r-base-core_*.deb ./r-cran-*.deb; do dpkg-deb -x "$deb" "$base/root"; done
python3 - "$base/root" <<'PY'
import sys,shutil
from pathlib import Path
r=Path(sys.argv[1]);etc=r/'usr/lib/R/etc'
for p in etc.iterdir():
 if p.is_symlink() and str(p.readlink()).startswith('/etc/R/'):
  t=r/str(p.readlink()).lstrip('/')
  if t.exists():p.unlink();shutil.copyfile(t,p)
p=etc/'Renviron'
if p.is_symlink():p.unlink()
shutil.copyfile(etc/'Renviron.ucf',p)
PY
