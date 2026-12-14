root <- "C:/Users/Marcel/Documents/Projetos/european-minor-crops-plant-protection-intelligence"
figdir <- file.path(root,"figures")
dir.create(figdir,showWarnings=FALSE,recursive=TRUE)
suppressPackageStartupMessages(library(ggplot2))
suppressPackageStartupMessages(library(dplyr))

green <- "#6EA921"
dark <- "#26351E"
theme_set(theme_minimal(base_size=11) + theme(
  plot.title=element_text(face="bold",colour=dark),
  plot.subtitle=element_text(colour="#667085"),
  panel.grid.minor=element_blank(),
  legend.position="bottom"
))

p <- read.csv(file.path(root,"data","processed","eumuda_official_grouped_crop_profile.csv"),check.names=FALSE)
top <- p %>% arrange(desc(official_priority_points)) %>% slice_head(n=20) %>%
  mutate(crop_name=factor(crop_name,levels=rev(crop_name)))
g1 <- ggplot(top,aes(x=official_priority_points,y=crop_name)) +
  geom_col(fill=green) +
  labs(title="Top crops by official EUMUDA priority points",
       subtitle="Grouped public Table of Needs; published prioritytotal aggregated by crop",
       x="Official EUMUDA priority points",y=NULL)
ggsave(file.path(figdir,"fig01_eumuda_crop_priority.png"),g1,width=8.5,height=6,dpi=300)

m <- read.csv(file.path(root,"data","processed","murpi_validated_v2_ranked_complete_cases.csv"),check.names=FALSE)
lab <- m %>% arrange(desc(MURPI_equal5)) %>% slice_head(n=10)
g2 <- ggplot(m,aes(x=median_annual_reported_area_ha,y=official_priority_points,
                   size=MURPI_equal5,colour=MURPI_equal5)) +
  geom_point(alpha=.78) +
  geom_text(data=lab,aes(label=crop_name),size=3,vjust=-.8,check_overlap=TRUE,show.legend=FALSE) +
  scale_x_log10(labels=scales::label_number(big.mark=",",accuracy=1)) +
  scale_colour_gradient(low="#BFD89F",high="#345D12") +
  scale_size_continuous(range=c(3,10)) +
  labs(title="Production scale and reported plant-protection priority",
       subtitle="Strict-v2 MURPI uses only Eurostat–EPPO mappings validated by public EPPO evidence",
       x="Median annual reported area, 2019–2024 (ha; log scale)",
       y="Official EUMUDA priority points",colour="MURPI",size="MURPI")
ggsave(file.path(figdir,"fig02_murpi_area_priority.png"),g2,width=8.5,height=6,dpi=300)

n <- read.csv(file.path(root,"data","processed","crop_pest_network_nodes.csv"),check.names=FALSE)
pests <- n %>% filter(node_type=="pest") %>% arrange(desc(weighted_priority_degree),desc(degree)) %>%
  slice_head(n=20) %>% mutate(label=factor(label,levels=rev(label)))
g3 <- ggplot(pests,aes(x=weighted_priority_degree,y=label)) +
  geom_col(fill=green) +
  labs(title="Highest-priority pest hubs in the EUMUDA crop–pest network",
       subtitle="Weighted degree = sum of published grouped EUMUDA priority points across linked crops",
       x="Weighted priority degree",y=NULL)
ggsave(file.path(figdir,"fig03_pest_network_hubs.png"),g3,width=8.5,height=6,dpi=300)

tr <- read.csv(file.path(root,"data","processed","crop_area_balanced_panel_annual.csv"),check.names=FALSE)
sel <- c("DAUCS","MABSD","CNISA","PEBAM","NIOTA")
names_map <- c(DAUCS="Carrot",MABSD="Apple",CNISA="Hemp",PEBAM="Avocado",NIOTA="Tobacco")
tr <- tr %>% filter(eppo_crop_code %in% sel) %>% mutate(crop=names_map[eppo_crop_code])
base <- tr %>% group_by(crop) %>% arrange(year,.by_group=TRUE) %>%
  mutate(index_2010=100*balanced_area_ha/first(balanced_area_ha)) %>% ungroup()
g4 <- ggplot(base,aes(x=year,y=index_2010,colour=crop)) +
  geom_line(linewidth=1) + geom_point(size=1.5) +
  labs(title="Selected crop-area trajectories in the balanced EUROSTAT panel",
       subtitle="All displayed crop mappings are validated; index = 100 at first available balanced-panel year",
       x=NULL,y="Area index",colour=NULL)
ggsave(file.path(figdir,"fig04_area_trend_index.png"),g4,width=8.5,height=5.5,dpi=300)

cat("figures generated\n")
print(list.files(figdir,pattern="fig0",full.names=FALSE))
