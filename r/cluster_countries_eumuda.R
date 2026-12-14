root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
d <- read.csv(file.path(root,"data","interim","eumuda_detailed_public.csv"),stringsAsFactors=FALSE,check.names=FALSE)
d <- d[d$priority != "0" & d$isocountry != "" & d$code_crop != "" & d$code_pest != "",]
d$key <- paste(d$code_crop,d$code_pest,sep="::")
countries <- sort(unique(d$isocountry))
keys <- sort(unique(d$key))
mat <- matrix(0L,nrow=length(countries),ncol=length(keys),dimnames=list(countries,keys))
for(i in seq_len(nrow(d))) mat[d$isocountry[i],d$key[i]] <- 1L

n <- nrow(mat)
jacc <- matrix(0,n,n,dimnames=list(countries,countries))
for(i in seq_len(n)){
  for(j in seq_len(n)){
    inter <- sum(mat[i,] & mat[j,])
    uni <- sum(mat[i,] | mat[j,])
    jacc[i,j] <- if(uni==0) NA_real_ else inter/uni
  }
}
diag(jacc) <- 1
dist_j <- as.dist(1-jacc)
hc <- hclust(dist_j,method="average")

distmat <- 1-jacc
sil_widths <- function(cl, D){
  out <- numeric(length(cl))
  groups <- sort(unique(cl))
  for(i in seq_along(cl)){
    same <- which(cl==cl[i] & seq_along(cl)!=i)
    if(length(same)==0){ out[i] <- 0; next }
    a <- mean(D[i,same])
    others <- groups[groups!=cl[i]]
    b <- min(sapply(others,function(g) mean(D[i,cl==g])))
    out[i] <- if(max(a,b)==0) 0 else (b-a)/max(a,b)
  }
  out
}
ks <- 2:min(8,n-1)
sil <- data.frame(k=ks,avg_silhouette=NA_real_)
for(ii in seq_along(ks)){
  cl <- cutree(hc,k=ks[ii])
  sil$avg_silhouette[ii] <- mean(sil_widths(cl,distmat))
}
best_k <- sil$k[which.max(sil$avg_silhouette)]
best <- cutree(hc,k=best_k)
best_sil <- sil_widths(best,distmat)
country_name <- tapply(d$country_name,d$isocountry,function(x) names(sort(table(x),decreasing=TRUE))[1])

out <- data.frame(
  isocountry=countries,
  country_name=as.character(country_name[countries]),
  cluster=as.integer(best[countries]),
  silhouette_width=best_sil,
  reported_active_pairs=rowSums(mat),
  stringsAsFactors=FALSE
)
out <- out[order(out$cluster,-out$silhouette_width),]
write.csv(out,file.path(root,"data","processed","eumuda_country_clusters.csv"),row.names=FALSE)
write.csv(sil,file.path(root,"data","metadata","eumuda_country_cluster_silhouette_by_k.csv"),row.names=FALSE)
write.csv(jacc,file.path(root,"data","processed","eumuda_country_jaccard_similarity.csv"),row.names=TRUE)

cat("countries",n,"active crop-pest pairs",ncol(mat),"best_k",best_k,"best silhouette",max(sil$avg_silhouette),"\n")
print(sil)
cat("\ncluster sizes\n"); print(table(out$cluster))
cat("\nassignments\n"); print(out,row.names=FALSE)
