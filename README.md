Nassau Candy Distributor – Business Analytics Project
Factory Reallocation & Shipping Optimization Recommendation System
Project Overview
This project analyses sales performance, product profitability, division-level results, and shipping-related information for Nassau Candy Distributor.
The objective is to identify business improvement opportunities through exploratory data analysis, product profitability evaluation, product segmentation, hypothetical cost-reduction scenarios, and data-driven business recommendations.
The project also discusses factory reallocation and shipping optimization as potential areas for further investigation. Actual factory reassignment or shipping savings cannot be established from the available data because important operational inputs are not provided.
Business Objectives
Analyse overall sales, gross profit, cost, and product performance.
Evaluate division-wise financial performance.
Identify high-demand and high-margin products.
Segment products using K-Means clustering as an exploratory analysis.
Identify products requiring profitability improvement.
Explore hypothetical cost-reduction scenarios.
Review shipping-date information and flag data-quality concerns.
Develop evidence-based business recommendations.
Tools and Technologies
Python
Jupyter Notebook
Streamlit
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Plotly
GitHub
Project Structure
```text
Nassau\_Candy\_Full\_Project/
│
├── data/
│   └── Nassau\_Candy\_Cleaned.csv
│
├── notebooks/
│   ├── Nassau\_Candy\_EDA.ipynb
│   ├── Nassau\_Candy\_Modeling.ipynb
│   ├── Nassau\_Candy\_Optimization.ipynb
│   └── README.md
│
├── results/
│   ├── Product\_Profitability.csv
│   ├── Division\_Performance.csv
│   ├── Nassau\_Final\_Business\_Recommendations.csv
│   ├── Nassau\_Candy\_Analysis.xlsx
│   ├── Nassau\_Candy\_Analysis\_Report.docx
│   ├── Video\_Presentation\_Guide.docx
│   └── README.md
│
├── Screenshots/
│   ├── Sales\_Analysis.png
│   ├── Profit\_Analysis.png
│   ├── Regional\_Sales.png
│   ├── Shipping\_Lead\_Time\_Distribution.png
│   ├── Shipping\_Lead\_Time\_Boxplot.png
│   └── README.md
│
├── app.py
├── requirements.txt
└── README.md
```
Project Workflow
1. Exploratory Data Analysis
Dataset inspection and data-quality checks.
Calculation of sales, cost, gross profit, and gross margin.
Product-level and division-level performance analysis.
Sales and profit visualizations.
Review of regional and shipping-related fields where available.
Investigation of recorded order and ship dates.
2. Product Profitability and Business Review
Product-level sales, cost, gross profit, and margin comparison.
Identification of high-contribution products.
Identification of low-margin products requiring review.
Division-level revenue and gross-profit contribution analysis.
3. Product Segmentation and Optimization Scenarios
Data preparation and product-level feature analysis.
K-Means clustering for exploratory product segmentation.
Review of the resulting product groups.
Hypothetical cost-reduction scenarios.
Identification of products for further cost and pricing investigation.
4. Final Business Recommendations
Summary of baseline business KPIs.
Prioritization of products requiring profitability review.
Recommendations for protecting high-contribution products.
Consideration of factory allocation and shipping optimization as future analysis areas, subject to additional data.
Executive-level findings and recommendations.
Key Business Findings
KPI	Result
Total Sales	$141,783.63
Total Gross Profit	$93,442.80
Total Cost	$48,340.83
Total Units Sold	38,654
Overall Gross Margin	65.90%
Additional findings:
The dataset contains 10,194 records and 15 unique products.
The five leading chocolate products by units sold account for approximately 96.43% of total units sold.
Kazookles has the lowest product gross margin at approximately 7.69%.
Everlasting Gobstopper has the highest product gross margin at 80.00%.
K-Means analysis is used to explore three product segments; these clusters are descriptive and should not be interpreted as predictive business outcomes.
The Chocolate division contributes approximately 92.88% of total sales and 95.06% of total gross profit.
Business Recommendations
Investigate Kazookles production costs, pricing, and sourcing to understand its low gross margin.
Review the pricing and cost structure of Fun Dip.
Monitor the profitability and operating costs of Nerds and SweeTARTS.
Protect the supply continuity of high-demand chocolate products.
Review product-level profitability and operational constraints before making factory reassignment decisions.
Use cost-reduction scenarios as planning estimates only, and validate assumptions before implementation.
Validate shipping-date information before using it to make delivery or logistics decisions.
Important Data Limitations
The recorded order dates span January 2024–December 2025, while ship dates span June 2026–June 2030. The resulting calculated lead times range from 904 to 1,642 days and require independent verification.
Customer coordinates are unavailable, limiting geographic distance analysis.
Factory production capacities are unavailable.
Alternative factory operating costs are unavailable.
The available data does not establish which factories are eligible to produce each product.
Actual factory reallocation savings, shipping savings, and delivery-time improvements cannot be confirmed.
Predictive delivery-time regression was not trained because the lead-time target requires verification.
Cost-reduction scenarios are hypothetical and do not represent realized savings.
Product clusters are exploratory segments, not forecasts or proof of causal product behavior.
Conclusion
This project demonstrates how business analytics techniques can support e-commerce sales analysis, product profitability evaluation, product segmentation, and business decision-making.
The findings highlight products and divisions that deserve management attention and provide a starting point for further supply-chain investigation. Reliable factory and shipping optimization would require validated shipment dates, customer locations, factory capacities, product-factory eligibility, and factory operating-cost information.
Project Classification
Domain: Business Analytics
Subdomain: E-commerce
Project Focus: Sales Analytics, Product Profitability, Product Segmentation, and Supply Chain Optimization.
