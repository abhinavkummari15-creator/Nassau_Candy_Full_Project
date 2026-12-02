# Nassau Candy Distributor — Product Profitability Analysis

**Business Analyst Internship Project | Unified Mentor**

## Project objective
Analyze product-level sales, costs, gross profit and gross margin; compare divisions; identify high- and low-margin products; examine profit concentration; and communicate findings through an interactive Streamlit dashboard.

## Repository structure
```text
Nassau_Candy_Full_Project/
├── data/
│   └── Nassau_Candy_Cleaned.csv
├── notebooks/
│   ├── Nassau_Candy_EDA.ipynb
│   ├── Nassau_Candy_Modeling.ipynb
│   └── Nassau_Candy_Optimization.ipynb
├── Screenshots/
│   ├── Profit_Analysis.png
│   ├── Sales_Analysis.png
│   ├── Regional_Sales.png
│   ├── Shipping_Lead_Time_Boxplot.png
│   └── Shipping_Lead_Time_Distribution.png
├── results/
│   ├── Product_Profitability.csv
│   ├── Division_Performance.csv
│   ├── Nassau_Final_Business_Recommendations.csv
│   ├── Nassau_Candy_Analysis.xlsx
│   ├── Nassau_Candy_Analysis_Report.docx
│   └── Video_Presentation_Guide.docx
├── app.py
├── requirements.txt
└── README.md
```

## Dataset
The included CSV is the cleaned dataset supplied for this project. It contains 10,194 records and fields for order dates, product, division, sales, units, cost and gross profit, plus calculated analysis fields.

## Key findings
- Total sales: **$141,783.63**
- Total cost: **$48,340.83**
- Gross profit: **$93,442.80**
- Overall gross margin: **65.90%**
- Units sold: **38,654**
- Chocolate division contributes approximately **92.88% of sales** and **95.06% of gross profit**.
- Kazookles has a comparatively low gross margin of **7.69%** and should be investigated for cost/pricing drivers.
- Other low-margin review candidates include Fun Dip, Nerds and SweeTARTS.

## Run the dashboard on Windows
Open PowerShell in this project folder and run:

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Then open the local URL printed by Streamlit, usually `http://localhost:8501`.

The dashboard loads `data/Nassau_Candy_Cleaned.csv` automatically. You can also upload a CSV from the sidebar.

## Run the notebooks
```powershell
py -m pip install -r requirements.txt
py -m notebook
```
Open the `notebooks` folder and run the notebooks from top to bottom. If using a different environment, update `DATA_PATH` in the first code cell to point to the CSV.

## Notebook guide
1. **EDA** — data structure, data quality checks, KPI calculations, product/division summaries and charts.
2. **Modeling** — descriptive profitability scoring and segmentation. This is an analytical prioritization model, not a machine-learning forecast.
3. **Optimization** — transparent what-if scenarios for margin improvement. Scenario outputs are hypothetical and must not be represented as realized savings.

## Important data-quality caution
The recorded order dates span January 2024–December 2025 while ship dates span June 2026–June 2030. These unusually large gaps should be validated with the data owner. Do not make delivery-performance claims from the shipping fields until corrected or confirmed.

## Scope and limitations
This project is a profitability analysis. The recommendations identify areas for investigation; they do not prove the causes of low margins or justify discontinuing products. Confirm cost components, pricing constraints, demand, and operational context with the business before taking action.
