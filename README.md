# Nassau Candy Distributor – Business Analytics Project

## Factory Reallocation & Shipping Optimization Recommendation System

### Project Overview
This project focuses on analysing sales performance, product profitability, factory operations, and shipping-related information for Nassau Candy Distributor.

The objective is to identify business improvement opportunities through data analysis, product segmentation, profitability evaluation, and business recommendations.

### Business Objectives
- Analyse overall sales, gross profit, and product performance.
- Evaluate factory-wise financial performance.
- Identify high-demand and high-margin products.
- Segment products using K-Means clustering.
- Identify products requiring profitability improvement.
- Explore hypothetical cost-reduction scenarios.
- Develop data-driven business recommendations.

### Tools and Technologies
- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- GitHub

### Project Structure

```text
Nassau-Candy-Ecommerce-Analytics/
│
├── notebooks/
│   ├── Nassau_Candy_EDA.ipynb
│   ├── Nassau_Candy_Optimization.ipynb
│   ├── Nassau_Candy_Modeling.ipynb
│   └── Nassau_Candy_Final_Recommendations.ipynb
│
├── results/
│   └── Nassau_Final_Business_Recommendations.csv
│
├── Screenshots/
│   ├── Sales_Analysis.png
│   ├── Profit_Analysis.png
│   ├── Regional_Sales.png
│   ├── Shipping_Lead_Time_Distribution.png
│   └── Shipping_Lead_Time_Boxplot.png
│
└── README.md
```

### Project Workflow

**1. Exploratory Data Analysis**
- Dataset inspection and data quality checks.
- Sales and profit analysis.
- Product and regional performance analysis.
- Shipping mode analysis.
- Lead-time investigation.

**2. Factory Performance and Optimization Analysis**
- Factory-wise sales and profitability analysis.
- Product-to-factory mapping.
- Factory-to-factory distance analysis.
- Alternative factory assignment scenarios.
- Product prioritization.

**3. Predictive Analysis and Optimization Modelling**
- Data preprocessing and feature preparation.
- Product-level profitability analysis.
- K-Means clustering.
- Product segmentation.
- Identification of products requiring business review.

**4. Final Business Recommendations**
- Baseline business KPI analysis.
- Product profitability review.
- Hypothetical cost-reduction scenario analysis.
- Business recommendations and executive summary.

### Key Business Findings

| KPI | Result |
|---|---:|
| Total Sales | $141,783.63 |
| Total Gross Profit | $93,442.80 |
| Total Cost | $48,340.83 |
| Total Units Sold | 38,654 |
| Overall Profit Margin | 65.91% |

Additional findings:
- The dataset contains 10,194 records and 15 unique products.
- Five major chocolate products account for approximately 96.43% of total units sold.
- Kazookles has the lowest product profit margin at 7.69%.
- Everlasting Gobstopper has the highest product profit margin at 80%.
- Product clustering identified three exploratory product segments.

### Business Recommendations

1. Investigate Kazookles production costs, pricing, and sourcing.
2. Review the pricing and cost structure of Fun Dip.
3. Monitor the profitability of Nerds and SweeTARTS.
4. Protect the supply continuity of high-demand chocolate products.
5. Evaluate product-level profitability before making factory reassignment decisions.
6. Explore cost-control opportunities through scenario analysis.

### Important Data Limitations

- Calculated shipping lead times range from 904 to 1,642 days and require independent verification.
- Customer coordinates are unavailable.
- Factory production capacities are unavailable.
- Alternative factory operating costs are unavailable.
- Actual shipping savings and delivery-time improvements cannot be confirmed.
- Predictive delivery-time regression models were not trained because the lead-time target requires verification.
- Cost-reduction scenarios are hypothetical, not actual savings.

### Conclusion

This project demonstrates how business analytics techniques can support e-commerce sales analysis, product profitability evaluation, factory performance assessment, and business decision-making.

The findings provide a foundation for further investigation into supply chain efficiency and operational improvements.

### Project Classification

**Domain:** Business Analytics

**Subdomain:** E-commerce

**Project Focus:** Sales Analytics, Product Profitability and Supply Chain Optimization.
