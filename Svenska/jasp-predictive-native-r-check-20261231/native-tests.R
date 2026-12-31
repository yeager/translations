args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 1L)
root <- args[[1]]
expressions <- parse(file = file.path(root, "R/predictiveAnalytics.R"))
wanted <- c(".scorePred", ".predanPlotTypeLabels", ".predanControlAreaLabel")
fixture <- new.env(parent = globalenv())
for (expr in expressions) {
  if (is.call(expr) && identical(expr[[1]], as.name("<-")) &&
      is.symbol(expr[[2]]) && as.character(expr[[2]]) %in% wanted)
    eval(expr, envir = fixture)
}
stopifnot(all(vapply(wanted, exists, logical(1), envir = fixture, inherits = FALSE)))
library(testthat)
fixture$test_that <- testthat::test_that
original <- readLines(file.path(root, "tests/testthat/test-regression-predictiveanalytics.R"), warn = FALSE)
# Only redirect namespace lookups to the unmodified functions parsed above.
isolated <- gsub("jaspPredictiveAnalytics:::", "", original, fixed = TRUE)
test_path <- tempfile(fileext = ".R")
writeLines(isolated, test_path)
results <- testthat::test_file(test_path, reporter = "summary", env = fixture)
summary <- as.data.frame(results)
print(summary[, intersect(c("test", "passed", "failed", "error", "skipped"), names(summary)), drop = FALSE])
stopifnot(nrow(summary) == 3L, all(summary$failed == 0L), !any(summary$error), !any(summary$skipped))
