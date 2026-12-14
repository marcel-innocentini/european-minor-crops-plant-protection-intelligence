root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
x <- read.csv(file.path(root,"data","processed","murpi_v0_exact_crosswalk.csv"),stringsAsFactors=FALSE,check.names=FALSE)
ok <- tolower(as.character(x$murpi_v0_complete_case)) == "true"
cols <- c("need_component_norm","breadth_component_norm","minor_status_component_norm","scarcity_component_norm")
x$murpi_r_equal <- NA_real_
x$murpi_r_equal[ok] <- rowMeans(x[ok,cols],na.rm=FALSE)
x$abs_diff_python_r <- abs(x$murpi_r_equal-x$murpi_v0_equal)
maxdiff <- max(x$abs_diff_python_r[ok],na.rm=TRUE)
meandiff <- mean(x$abs_diff_python_r[ok],na.rm=TRUE)
rank_r <- rep(NA_real_,nrow(x))
rank_r[ok] <- rank(-x$murpi_r_equal[ok],ties.method="min",na.last="keep")
rank_diff <- abs(rank_r-x$murpi_v0_rank)
out <- data.frame(
 metric=c("complete_cases","max_abs_score_difference","mean_abs_score_difference","max_abs_rank_difference","all_scores_match_tolerance_1e-12"),
 value=c(sum(ok),maxdiff,meandiff,max(rank_diff[ok],na.rm=TRUE),maxdiff < 1e-12)
)
write.csv(out,file.path(root,"data","metadata","murpi_v0_python_r_validation.csv"),row.names=FALSE)
write.csv(x,file.path(root,"data","metadata","murpi_v0_python_r_row_comparison.csv"),row.names=FALSE)
print(out)
