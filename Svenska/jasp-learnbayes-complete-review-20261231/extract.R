base <- path.expand("~/.cache/jasp-native-r-20261231")
src <- path.expand("~/.cache/jasp-learnbayes-sv-20261231/source")
expressions <- parse(file=file.path(base, "jasp-translate.R"))
for (e in expressions)
  if (is.call(e) && identical(e[[1]], as.name("<-")) && is.symbol(e[[2]]) &&
      as.character(e[[2]]) %in% c("jaspXgettext", "jaspXgettext2pot"))
    eval(e)
jaspXgettext2pot(src, file.path(src, "jasp-extracted.pot"), name="jaspLearnBayes")
