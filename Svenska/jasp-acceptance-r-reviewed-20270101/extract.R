args <- commandArgs(trailingOnly=TRUE)
src <- args[1]
base <- path.expand("~/.cache/jasp-native-r-20261231")
for (e in parse(file=file.path(base,"jasp-translate.R")))
  if (is.call(e) && identical(e[[1]],as.name("<-")) && is.symbol(e[[2]]) &&
      as.character(e[[2]]) %in% c("jaspXgettext","jaspXgettext2pot")) eval(e)
jaspXgettext2pot(src, "R-source.pot", name="jaspAcceptanceSampling")
