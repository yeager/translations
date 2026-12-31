root <- commandArgs(trailingOnly=TRUE)[1]
values <- character()
walk <- function(x) {
 if (missing(x)) return()
 if (is.call(x)) {
  f <- x[[1L]]
  if (is.symbol(f) && as.character(f) %in% c("gettext","gettextf")) {
   a <- as.list(x)[-1L]
   nm <- names(a)
   if (as.character(f) == "gettextf") {
    v <- if (!is.null(nm) && "fmt" %in% nm) a[["fmt"]] else a[[1L]]
    if (is.character(v)) values <<- c(values,v)
   } else {
    for (i in seq_along(a)) {
     if (!is.null(nm) && nm[i] %in% c("domain")) next
     v <- tryCatch(a[[i]],error=function(e) NULL)
     if (is.character(v)) values <<- c(values,v)
    }
   }
  }
  for (i in seq_along(x)) tryCatch(walk(x[[i]]),error=function(e) NULL)
 } else if (is.expression(x) || is.pairlist(x)) {
  for (i in seq_along(x)) tryCatch(walk(x[[i]]),error=function(e) NULL)
 }
}
for (f in list.files(file.path(root,"R"),pattern="\\.R$",full.names=TRUE)) walk(parse(file=f))
values <- unique(values)
con <- file(commandArgs(trailingOnly=TRUE)[2],"wb")
for (v in values) {
 b <- charToRaw(enc2utf8(v))
 writeBin(as.integer(length(b)),con,size=4,endian="little")
 writeBin(b,con)
}
close(con)
cat("Literal strings:",length(values),"\n")
