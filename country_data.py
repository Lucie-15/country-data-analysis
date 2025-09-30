import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("country_data.xlsx")

print("\n First 5 Rows:")
print(df.head())

print("\n Summary Stats:")
print(df.describe())


top_gdp = df.sort_values(by='GDP_Billions', ascending=False).head(5)
print("\n Top 5 Countries by GDP:")
print(top_gdp[['Country', 'GDP_Billions']])

top_pop = df.sort_values(by='Population_Millions', ascending=False).head(5)
print("\n Top 5 Countries by Population:")
print(top_pop[['Country', 'Population_Millions']])

avg_life = df.groupby('Continent')['Life_Expectancy'].mean().sort_values(ascending=False)
print("\n Avg Life Expectancy by Continent:")
print(avg_life)

correlation = df['GDP_Billions'].corr(df['Life_Expectancy'])
print(f"\n Correlation between GDP and Life Expectancy: {correlation:.2f}")


plt.figure(figsize=(12,6))
sns.barplot(data=df.sort_values(by="GDP_Billions", ascending=False), x="Country", y="GDP_Billions", palette="viridis")
plt.title("GDP by Country")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


continent_pop = df.groupby('Continent')['Population_Millions'].sum()
plt.figure(figsize=(8,8))
continent_pop.plot(kind='pie', autopct='%1.1f%%', startangle=140, shadow=True)
plt.title("Population by Continent")
plt.ylabel("")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x='Literacy_Rate', y='Internet_Users_Percent', hue='Continent', s=100)
plt.title("Literacy Rate vs Internet Usage")
plt.grid(True)
plt.tight_layout()
plt.show()


plt.figure(figsize=(12,6))
sns.lineplot(data=df.sort_values(by='Life_Expectancy'), x='Country', y='Life_Expectancy', marker='o')
plt.title("Life Expectancy by Country")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

summary = df[['Country', 'Population_Millions', 'GDP_Billions', 'Life_Expectancy']]
summary.to_excel("country_summary.xlsx", index=False)
print("\n Summary exported to 'country_summary.xlsx'")
