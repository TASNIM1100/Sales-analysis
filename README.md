# Sales Analytics End-to-End Project

## Problem Statement
Businesses need clear visibility into sales performance across regions, categories, and time.  
This project analyzes sales data, cleans it, generates insights, and provides an interactive dashboard for decision-making.

## Dataset Used
- **Name:** Sample Superstore Sales Dataset (publicly used dataset)
- **Suggested Source:** [Kaggle - Sample Superstore](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- Place the CSV file inside `data/` and name it `raw_dataset.csv`.

## Tools Used
- Python
- pandas
- numpy
- matplotlib
- seaborn
- Jupyter Notebook
- Streamlit

## Project Features
- Data loading and structure checks
- Data cleaning (missing values, duplicates, column names, data types)
- Exploratory Data Analysis (summary stats, groupby, correlation)
- Four core visualizations:
  - Bar chart
  - Line chart
  - Histogram
  - Heatmap
- Interactive Streamlit dashboard with filters and KPIs
- Modular Python code in `src/` for reusability

## Project Structure
```text
project/
│── data/
│   └── raw_dataset.csv
│── notebooks/
│   └── analysis.ipynb
│── app/
│   └── app.py
│── src/
│   ├── data_cleaning.py
│   └── analysis.py
│── requirements.txt
│── README.md
```

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Add dataset file:
   - Save your CSV as `data/raw_dataset.csv`
3. Run notebook:
   - Open `notebooks/analysis.ipynb` in Jupyter and run all cells
4. Run dashboard:
   ```bash
   streamlit run app/app.py
   ```

## Insights Found (Example)
- Sales concentration by region helps prioritize sales strategy and inventory allocation.
- Monthly trends can indicate seasonal demand, useful for planning stock and staffing.
- Product categories with high sales can be promoted as lead products.
- Discount and profit relationships can reveal when discounting is hurting margins.
