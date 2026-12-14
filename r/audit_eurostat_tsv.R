root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
indir <- file.path(root, "data", "raw", "eurostat")
files <- list.files(indir, pattern="_full\\.tsv$", full.names=TRUE)
summary_rows <- list()
dim_rows <- list()
flag_rows <- list()

for (f in files) {
  ds <- toupper(sub("_FULL\\.TSV$", "", basename(f), ignore.case=TRUE))
  d <- read.delim(f, sep="\t", header=TRUE, quote="", comment.char="",
                  check.names=FALSE, stringsAsFactors=FALSE, colClasses="character")
  names(d) <- trimws(names(d))
  key_name <- names(d)[1]
  dim_text <- sub("\\\\TIME_PERIOD$", "", key_name)
  dim_names <- strsplit(dim_text, ",", fixed=TRUE)[[1]]
  keys <- strsplit(d[[1]], ",", fixed=TRUE)
  maxlen <- max(lengths(keys))
  kmat <- do.call(rbind, lapply(keys, function(x) c(x, rep(NA_character_, maxlen-length(x)))))
  if (length(dim_names) == ncol(kmat)) colnames(kmat) <- dim_names
  time_cols <- names(d)[-1]
  vals <- unlist(d[-1], use.names=FALSE)
  vals <- trimws(vals)
  missing <- vals == "" | grepl("^:", vals)
  observed <- vals[!missing]
  flag <- sub("^[+-]?[0-9]+(?:\\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?\\s*", "", observed)
  flag[flag == observed] <- ""
  flag[flag == ""] <- "none"
  ft <- sort(table(flag), decreasing=TRUE)

  years_num <- suppressWarnings(as.integer(time_cols))
  summary_rows[[length(summary_rows)+1]] <- data.frame(
    dataset=ds,
    file=basename(f),
    bytes=file.info(f)$size,
    series_rows=nrow(d),
    time_columns=length(time_cols),
    first_period=if(all(is.na(years_num))) time_cols[1] else min(years_num, na.rm=TRUE),
    last_period=if(all(is.na(years_num))) tail(time_cols,1) else max(years_num, na.rm=TRUE),
    cell_universe=length(vals),
    observed_cells=sum(!missing),
    missing_or_suppressed_cells=sum(missing),
    observed_share=round(sum(!missing)/length(vals),6),
    stringsAsFactors=FALSE
  )
  if (!is.null(colnames(kmat))) {
    for (j in seq_len(ncol(kmat))) {
      dim_rows[[length(dim_rows)+1]] <- data.frame(
        dataset=ds, dimension=colnames(kmat)[j],
        unique_codes=length(unique(kmat[,j][!is.na(kmat[,j]) & kmat[,j]!=""])),
        stringsAsFactors=FALSE
      )
    }
  }
  for (nm in names(ft)) {
    flag_rows[[length(flag_rows)+1]] <- data.frame(dataset=ds, flag=nm, n=as.integer(ft[[nm]]), stringsAsFactors=FALSE)
  }
}
write.csv(do.call(rbind, summary_rows), file.path(root,"data","metadata","eurostat_full_audit.csv"), row.names=FALSE)
write.csv(do.call(rbind, dim_rows), file.path(root,"data","metadata","eurostat_dimension_counts.csv"), row.names=FALSE)
write.csv(do.call(rbind, flag_rows), file.path(root,"data","metadata","eurostat_flag_counts.csv"), row.names=FALSE)
cat("Audited", length(files), "full TSV datasets\n")
print(do.call(rbind, summary_rows))
