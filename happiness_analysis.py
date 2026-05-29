import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD DATASET

data=pd.read_csv("world_happiness.csv")


# EXPLORE DATASET

print("Dataset Shape: ",data.shape)
print("Columns: ",data.columns)

# TOP 10 HAPPIEST COUNTRIES

top_10=data.nlargest(10,"Score")

plt.figure(figsize=(10,6))
sns.barplot(data=top_10,x="Score",y="Country or region",palette="magma")
plt.title("Top 10 Happiest Countries")
plt.savefig("top_10_happiest_countries.png")
plt.show()

# GDP Vs HAPPINESS

plt.figure(figsize=(8,6))
sns.scatterplot(data=data,x="GDP per capita",y="Score",hue="Score",palette="coolwarm")
plt.title("GDP Vs Happiness Score")
plt.savefig("GDP_Vs_Happiness.png")
plt.show()

# CORRELATION HEATMAP

plt.figure(figsize=(10,6))
sns.heatmap(data.select_dtypes(include=['number']).corr(),annot=True,cmap="viridis",linewidths=0.5)
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

# AVERAGE HAPPINESS BY TOP 10 REGION

region_avg=data.groupby("Country or region")["Score"].mean().reset_index()
avg_top_10=region_avg.head(10)
plt.figure(figsize=(10,6))
sns.barplot(data=avg_top_10,x="Country or region",y="Score",palette="Set2")
plt.xticks(rotation=45)
plt.title("Average Happiness by Top 10 Region")
plt.savefig("top10_region_avg.png")
plt.show()
