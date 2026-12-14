root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
x <- read.csv(file.path(root,"data","processed","murpi_validated_v2_all_crops.csv"),stringsAsFactors=FALSE,check.names=FALSE)
ok <- tolower(as.character(x$murpi_complete_case)) == "true"
components <- c("c_priority","c_geography","c_pest_diversity","c_minor_prevalence","c_economic_scale")
weights <- rep(0.20,5)
x$MURPI_equal5_R <- NA_real_
x$MURPI_equal5_R[ok] <- as.numeric(as.matrix(x[ok,components]) %*% weights) * 100
x$abs_diff <- abs(x$MURPI_equal5_R - x$MURPI_equal5)
rank_r <- rep(NA_real_,nrow(x))
rank_r[ok] <- rank(-x$MURPI_equal5_R[ok],ties.method="min",na.last="keep")
x$rank_R <- rank_r
x$rank_diff <- abs(x$rank_R - x$MURPI_equal5_rank)
out <- data.frame(
  metric=c("complete_cases","max_abs_score_difference","mean_abs_score_difference","max_abs_rank_difference","all_scores_match_tolerance_1e-12"),
  value=c(sum(ok),max(x$abs_diff[ok],na.rm=TRUE),mean(x$abs_diff[ok],na.rm=TRUE),max(x$rank_diff[ok],na.rm=TRUE),max(x$abs_diff[ok],na.rm=TRUE)<1e-12)
)
write.csv(out,file.path(root,"data","metadata","murpi_validated_v2_python_r_validation.csv"),row.names=FALSE)
write.csv(x,file.path(root,"data","metadata","murpi_validated_v2_python_r_rows.csv"),row.names=FALSE)
print(out)
