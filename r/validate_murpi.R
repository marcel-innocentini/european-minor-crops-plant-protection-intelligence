root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
x <- read.csv(file.path(root,"data","processed","murpi_experimental_all_mapped_crops.csv"), stringsAsFactors=FALSE, check.names=FALSE)

pct_rank <- function(v) {
  ok <- !is.na(v)
  out <- rep(NA_real_, length(v))
  out[ok] <- rank(v[ok], ties.method="average") / sum(ok)
  out
}

r_priority <- pct_rank(x$official_priority_points)
r_geo <- pct_rank(x$member_countries_count)
r_pest <- pct_rank(x$unique_pests)
r_minor <- x$minor_share_reported
r_scale <- pct_rank(log1p(x$median_annual_reported_area_ha))

complete <- complete.cases(r_priority,r_geo,r_pest,r_minor,r_scale)
r_equal <- rep(NA_real_, nrow(x))
r_need <- rep(NA_real_, nrow(x))
r_scale_bal <- rep(NA_real_, nrow(x))
r_equal[complete] <- 100*(0.20*r_priority[complete]+0.20*r_geo[complete]+0.20*r_pest[complete]+0.20*r_minor[complete]+0.20*r_scale[complete])
r_need[complete] <- 100*(0.40*r_priority[complete]+0.20*r_geo[complete]+0.15*r_pest[complete]+0.15*r_minor[complete]+0.10*r_scale[complete])
r_scale_bal[complete] <- 100*(0.30*r_priority[complete]+0.20*r_geo[complete]+0.15*r_pest[complete]+0.15*r_minor[complete]+0.20*r_scale[complete])

maxdiff <- function(a,b) max(abs(a-b), na.rm=TRUE)
res <- data.frame(
  scenario=c("MURPI_equal5","MURPI_need_heavy","MURPI_scale_balanced"),
  max_abs_difference=c(
    maxdiff(r_equal,x$MURPI_equal5),
    maxdiff(r_need,x$MURPI_need_heavy),
    maxdiff(r_scale_bal,x$MURPI_scale_balanced)
  )
)
res$pass <- res$max_abs_difference < 1e-10
write.csv(res,file.path(root,"data","metadata","murpi_python_r_validation.csv"),row.names=FALSE)

out <- data.frame(
  eppo_crop_code=x$eppo_crop_code,
  R_MURPI_equal5=r_equal,
  R_MURPI_need_heavy=r_need,
  R_MURPI_scale_balanced=r_scale_bal
)
write.csv(out,file.path(root,"data","processed","murpi_r_recalculation.csv"),row.names=FALSE)
print(res)
cat("all_pass",all(res$pass),"\n")
