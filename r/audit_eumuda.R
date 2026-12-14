root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
detail_path <- file.path(root,"data","interim","eumuda_detailed_public.csv")
group_path <- file.path(root,"data","interim","eumuda_grouped_public.csv")
d <- read.csv(detail_path, stringsAsFactors=FALSE, na.strings=c("","NA"), check.names=FALSE)
g <- read.csv(group_path, stringsAsFactors=FALSE, na.strings=c("","NA"), check.names=FALSE)

clean_unique <- function(x) length(unique(x[!is.na(x) & trimws(as.character(x))!=""]))
yr <- suppressWarnings(as.integer(d$year_need))

keycols <- c("code_crop","code_pest","isocountry","year_need","area_of_use","function_description")
valid_keycols <- intersect(keycols,names(d))
dup_key <- if(length(valid_keycols)>0) duplicated(d[valid_keycols]) else rep(FALSE,nrow(d))

sumtab <- data.frame(
  metric=c(
    "detailed_records","unique_need_ids","duplicate_need_ids","duplicate_semantic_keys",
    "unique_countries","unique_crop_codes","unique_pest_codes","unique_functions",
    "first_need_year","last_need_year","missing_crop_code","missing_pest_code",
    "missing_country","missing_priority","grouped_records","grouped_unique_crop_codes",
    "grouped_unique_pest_codes"
  ),
  value=c(
    nrow(d),clean_unique(d$id_use_crop),sum(duplicated(d$id_use_crop)),sum(dup_key),
    clean_unique(d$isocountry),clean_unique(d$code_crop),clean_unique(d$code_pest),clean_unique(d$function_description),
    min(yr,na.rm=TRUE),max(yr,na.rm=TRUE),
    sum(is.na(d$code_crop)|trimws(d$code_crop)==""),sum(is.na(d$code_pest)|trimws(d$code_pest)==""),
    sum(is.na(d$isocountry)|trimws(d$isocountry)==""),sum(is.na(d$priority)|trimws(d$priority)==""),
    nrow(g),clean_unique(g$code_crop),clean_unique(g$code_pest)
  ),
  stringsAsFactors=FALSE
)

priority <- as.data.frame(sort(table(d$priority,useNA="ifany"),decreasing=TRUE),stringsAsFactors=FALSE)
names(priority) <- c("priority","n")
country <- as.data.frame(sort(table(d$isocountry,useNA="ifany"),decreasing=TRUE),stringsAsFactors=FALSE)
names(country) <- c("country","n")
year <- as.data.frame(sort(table(d$year_need,useNA="ifany"),decreasing=TRUE),stringsAsFactors=FALSE)
names(year) <- c("year","n")
status <- as.data.frame(sort(table(d$status_description,useNA="ifany"),decreasing=TRUE),stringsAsFactors=FALSE)
names(status) <- c("status","n")

g$prioritytotal_num <- suppressWarnings(as.numeric(g$prioritytotal))
g$nbroccurence_num <- suppressWarnings(as.numeric(g$nbroccurence))
top <- g[order(-g$prioritytotal_num,-g$nbroccurence_num),c("code_crop","crop","code_pest","scientific_pest","pest","nbroccurence","prioritytotal","zones","function_description")]
top <- head(top,25)

write.csv(sumtab,file.path(root,"data","metadata","eumuda_audit_summary.csv"),row.names=FALSE)
write.csv(priority,file.path(root,"data","metadata","eumuda_priority_counts.csv"),row.names=FALSE)
write.csv(country,file.path(root,"data","metadata","eumuda_country_counts.csv"),row.names=FALSE)
write.csv(year,file.path(root,"data","metadata","eumuda_year_counts.csv"),row.names=FALSE)
write.csv(status,file.path(root,"data","metadata","eumuda_status_counts.csv"),row.names=FALSE)
write.csv(top,file.path(root,"data","processed","eumuda_top_grouped_priority.csv"),row.names=FALSE)
cat("EUMUDA audit\n")
print(sumtab)
cat("\nPriority counts\n"); print(priority)
cat("\nTop grouped priorities\n"); print(head(top,10))
