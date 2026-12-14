root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
x <- read.csv(file.path(root,"data","interim","eumuda_minor_major_crops.csv"),stringsAsFactors=FALSE,check.names=FALSE)
cat("rows",nrow(x),"\n")
cat("countries",length(unique(x$country_name)),"\n")
cat("crop_codes",length(unique(x$crop_eppo_code)),"\n")
cat("status\n"); print(table(x$is_minor,useNA="ifany"))
cat("last_update_year\n"); print(sort(table(x$last_update_year,useNA="ifany"),decreasing=TRUE))
cat("missing_code",sum(is.na(x$crop_eppo_code)|trimws(x$crop_eppo_code)==""),"\n")
write.csv(data.frame(metric=c("records","countries","crop_codes","minor","major","missing_crop_code"),value=c(nrow(x),length(unique(x$country_name)),length(unique(x$crop_eppo_code)),sum(x$is_minor=="minor",na.rm=TRUE),sum(x$is_minor=="major",na.rm=TRUE),sum(is.na(x$crop_eppo_code)|trimws(x$crop_eppo_code)==""))),file.path(root,"data","metadata","eumuda_minor_major_audit.csv"),row.names=FALSE)
