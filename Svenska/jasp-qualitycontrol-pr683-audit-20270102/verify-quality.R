root <- Sys.getenv("QUALITY_ROOT")
failures <- 0L
for (file in c("TimeWeightedCharts.R", "variablesChartsSubgroups.R", "processCapabilityStudies.R")) {
  path <- file.path(root, "R", file)
  lines <- readLines(path)
  parse(file = path)
  start <- grep("removalNote <- if \\(wideFormat\\)", lines)
  stopifnot(length(start) == 1)
  end <- grep("plotNotes <- paste0\\(plotNotes, sprintf\\(removalNote", lines)
  stopifnot(length(end) == 1)
  expr <- parse(text = lines[start:(end - 1)])
  for (wideFormat in c(FALSE, TRUE)) {
    for (nDroppedStageRows in c(1L, 15L)) {
      eval(expr)
      noun <- if (wideFormat) "subgroup(s)" else "observation(s)"
      expected <- sprintf("Removed %i %s that were not assigned to any stage.<br>", nDroppedStageRows, noun)
      if (!identical(sprintf(removalNote, nDroppedStageRows), expected)) failures <- failures + 1L
    }
  }
  cat(file, "4 cases checked\n")
}

cat("Mismatches:", failures, "\n")
if (failures) quit(status = 1L)
