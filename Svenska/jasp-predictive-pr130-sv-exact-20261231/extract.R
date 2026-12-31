base <- path.expand("~/.cache/jasp-native-r-20261231")
expressions <- parse(file=file.path(base, "jasp-translate.R"))
for (e in expressions)
  if (is.call(e) && identical(e[[1]], as.name("<-")) && is.symbol(e[[2]]) &&
      as.character(e[[2]]) %in% c("jaspXgettext", "jaspXgettext2pot"))
    eval(e)
stopifnot(exists("jaspXgettext2pot"))
jaspXgettext2pot(file.path(base, "predictive-source"),
                file.path(base, "predictive-source/jasp-extracted.pot"),
                name="jaspPredictiveAnalytics")
