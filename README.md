# 🌍 Country Data Analysis with Python

This project analyzes a dataset containing various metrics about countries, such as GDP, population, life expectancy, literacy rate and internet usage. The goal is to extract insights and visualize global patterns using Python libraries like `pandas`, `matplotlib` and `seaborn`.

---

## 📁 Dataset

The dataset (`country_data.xlsx`) contains the following columns:

- **Country**
- **Continent**
- **Population_Millions**
- **GDP_Billions**
- **Life_Expectancy**
- **Literacy_Rate**
- **Internet_Users_Percent**

---

## 📊 Key Analyses

- Top 5 countries by **GDP**
- Top 5 countries by **population**
- Average **life expectancy** by continent
- Correlation between **GDP** and **life expectancy**
- **GDP by Country** (bar chart)
- **Population distribution** by continent (pie chart)
- **Literacy rate vs Internet usage** (scatter plot)
- **Life expectancy** per country (line plot)

---

## 📦 Output

A summary Excel file `country_summary.xlsx` is generated with selected fields:

- Country
- Population (Millions)
- GDP (Billions)
- Life Expectancy

---

## 🛠️ Libraries Used

- `pandas`
- `matplotlib`
- `seaborn`
- `openpyxl` (required for writing Excel)

Install dependencies:
```bash
pip install pandas matplotlib seaborn openpyxl
