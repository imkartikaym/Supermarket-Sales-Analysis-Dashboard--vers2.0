# 🛒 Supermarket Sales Analysis Dashboard – V2

**SapphireIQ | Data Analytics Internship Project**

## 📌 Project Overview

This project focuses on analysing supermarket sales data to understand product performance, outlet performance, category-wise sales contributions, product visibility and statistical sales patterns.

The objective is to transform raw supermarket data into meaningful business insights through an interactive dashboard that supports better management decisions.

## 🎯 Business Objectives

### 1. Overall Sales Performance
- Calculate total sales revenue.
- Identify average sales value per record.
- Analyse average product visibility across the supermarket.

### 2. Product Category & Sales Comparison
- Compare the contribution of the top four product categories against the remaining categories.
- Identify the highest- and lowest-performing product categories.
- Compare total sales across different outlet types.

### 3. Outlet Performance & Sales Relationships
- Compare Low Fat and Regular product sales across outlet types.
- Analyse the relationship between product visibility and sales.
- Evaluate category-wise sales contributions across outlet types.

### 4. Statistical Analysis of Sales
- Calculate mean, median, minimum and maximum sales.
- Measure sales variation using standard deviation.
- Identify unusual sales records using the IQR method.
- Compare average sales across product categories, outlet types and outlet locations.

## 📊 Dataset Information

- **Dataset:** Supermarket Sales Analysis Dashboard V2
- **Worksheet:** BlinkIT Grocery Data
- **Total Records:** 8,523
- **Total Columns:** 12
- **Product Categories:** 16
- **Outlet Identifiers:** 10
- **Outlet Types:** 4
- **Outlet Location Tiers:** 3

### Dataset Attributes
- Item Fat Content
- Item Identifier
- Item Type
- Outlet Establishment Year
- Outlet Identifier
- Outlet Location Type
- Outlet Size
- Outlet Type
- Item Visibility
- Item Weight
- Sales
- Rating

## 📈 Key Business Findings

| Metric | Result |
|---|---:|
| Total Sales | 1,201,681.49 |
| Average Sales | 140.99 |
| Median Sales | 143.01 |
| Minimum Sales | 31.29 |
| Maximum Sales | 266.89 |
| Average Item Visibility | 0.0661 |
| Standard Deviation | 62.28 |
| Top Four Category Contribution | 50.60% |
| Remaining Category Contribution | 49.40% |
| Visibility–Sales Correlation | -0.0013 |

### Key Observations
- Fruits and Vegetables is the highest-sales category.
- Seafood is the lowest-sales category.
- Supermarket Type1 generates the highest total sales.
- Product visibility and sales show almost no linear correlation in this dataset.
- No sales records were identified as outliers using the 1.5 × IQR rule.

## 🧹 Data Cleaning & Preparation

- Standardised inconsistent Item Fat Content values.
- Converted numerical columns into appropriate numeric formats.
- Checked missing values and duplicate records.
- Retained missing Item Weight values for quality reporting rather than applying unsupported imputation.
- Prepared data for statistical analysis and visualisation.

## 🛠️ Technology Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- SQL
- Jupyter Notebook
- Git & GitHub

## 📊 Dashboard Features

- Overall sales KPI cards.
- Category-wise sales analysis.
- Top four category contribution.
- Outlet-wise sales comparison.
- Low Fat vs Regular sales analysis.
- Product visibility vs sales relationship.
- Category contribution across outlet types.
- Statistical analysis of sales.
- IQR-based outlier detection.
- Interactive filters and downloadable filtered data.

## 📁 Project Structure

```text
supermarket-sales-analysis-dashboard-v2/
│
├── data/
│   ├── Supermarket Sales Analysis Dashboard V2.xlsx
│   └── README.md
│
├── dashboard/
│   └── app.py
│
├── notebooks/
│   ├── exploratory_data_analysis.ipynb
│   └── README.md
│
├── sql/
│   └── analysis_queries.sql
│
├── src/
│   ├── data_cleaning.py
│   └── analysis.py
│
├── visuals/
│   └── README.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/supermarket-sales-analysis-dashboard-v2.git
```

### Step 2: Navigate to the project

```bash
cd supermarket-sales-analysis-dashboard-v2
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Launch the dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the following address:

`http://localhost:8501`

## 🚀 Future Improvements

- Develop an interactive Excel dashboard with PivotTables, PivotCharts and slicers.
- Introduce advanced statistical analysis.
- Improve dashboard design and user experience.
- Deploy the dashboard online.
- Expand the analysis with additional outlet and product datasets.

## 👨‍💻 Project Credits

**Developed as part of the SapphireIQ Data Analytics Internship Project.**

**Project:** Supermarket Sales Analysis Dashboard – Version 2

**Focus Areas:** Data Cleaning | Exploratory Data Analysis | Statistical Analysis | Business Intelligence | Data Visualization

---

*Turning raw supermarket data into meaningful business insights through data analytics.*
