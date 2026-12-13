# Retail Sales Data Analysis | Python & Pandas
# Sales Performance, Profitability, and Business Insights (2022–2025)
## By: Paolo Ignacio
### Date: November 2026
### Tools: Python | Pandas | NumPy | Matplotlib | Seaborn | VScode
### Focus: Data Cleaning | Exploratory Data Analysis | Data Visualization 
### Dataset Source: https://www.kaggle.com/datasets/danielsowah123/retail-sales-dataset

## Project Overview
This project presents an exploratory data analysis (EDA) of retail sales transactions from 2022 to 2025 using Python and Pandas.
The primary objective is to transform raw transactional data into meaningful business insights by examining sales performance, profitability, discount strategies, and sales channel contributions.

The analysis follows a structured data analytics workflow, including data acquisition, data cleaning, data preparation, exploratory analysis, visualization, and interpretation of results.

Through this project, I demonstrate practical Python data analysis skills while applying analytical techniques to evaluate business performance and identify opportunities for data-driven decision-making.

## Dataset Description
The dataset, Sales Transactions 2022–2025, was obtained from Kaggle and contains retail transaction records covering six countries:

*	Canada
*	United States
*	United Kingdom
*	Germany
*	France
*	Australia

The dataset includes information about sales transactions, products, customers, discounts, profit, sales channels, and other operational variables.

## Project Objectives
The analysis addresses three primary business questions:
1.	Sales Performance: How have total sales and profitability changed between 2022 and 2025?
2.	Sales Channel Performance: Which sales channels contribute the most to total revenue?
3.	Discounts and Profitability: What relationship exists between discount percentages and profit margins?

## Data Analysis Methodology
### 1. Data Acquisition
- Imported the CSV dataset into Python using Pandas.
- Examined dataset dimensions, column structures, and data types.
### 2. Data Cleaning
- Identified missing values and duplicate records.
- Removed six columns considered unnecessary for the selected analyses.
- Handled missing observations and removed duplicate transactions.
- Converted date-related columns into appropriate datetime formats.
- Created a cleaned dataset for subsequent analysis.
### 3. Data Preparation
- Selected relevant variables for each analytical objective.
- Applied Pandas groupby(), agg(), and pivot_table() operations.
- Reshaped data using melt() where appropriate.
- Calculated annual sales, total profits, average discounts, and profit margins.
### 4. Exploratory Data Analysis and Visualization
The project is organized into five analytical sections:
- Section A: Annual Sales Trends Analysis.
- Section B: Annual Profit Margin Analysis.
- Section C: Discount Percentage vs. Profit Margin.
- Section D: Sales Channel Performance.
- Section E: Annual Sales Trends and Revenue Contribution by Channel.

Visualizations were developed using Matplotlib and Seaborn to communicate analytical findings.

## Key Findings
### Sales Performance
Annual sales experienced fluctuations between 2022 and 2024, followed by a significant recovery in 2025, reaching approximately $2.19 million in revenue.
### Profitability
Despite increased revenue, the company's profit margin declined to 19.76% in 2025, indicating that higher sales revenue did not necessarily translate into improved profit margins.
### Sales Channel Contributions
The analysis identified the following revenue distribution:
•	Online: 37.8%
•	Retail Store: 29.7%
•	B2B Portal: 25.8%
•	Phone Order: 6.7%
The Online channel emerged as the largest revenue contributor, while the three leading channels collectively accounted for approximately 93.3% of total sales.
### Discounts and Profitability
The analysis identified a potential inverse relationship between average discount percentages and profit margins.
Higher discounts were generally associated with lower profit margins, suggesting that promotional strategies should be evaluated carefully to balance revenue growth and profitability.
These findings are observational and do not establish a causal relationship between discounts and sales growth.
### Business Recommendations
Based on the analysis, the following recommendations are proposed:
1.	Strengthen Online Sales: Continue investing in the highest-performing revenue channel.
2.	Expand B2B Opportunities: Explore strategies to improve business partnerships and customer retention.
3.	Evaluate Channel Efficiency: Assess the operational costs and profitability of lower-performing sales channels.
4.	Optimize Discount Strategies: Evaluate whether additional sales generated through promotions compensate for reduced profit margins.
5.	Monitor Profitability: Track revenue growth alongside profit margins to support sustainable business performance.
### Technical Skills Demonstrated
•	Python programming for data analysis
•	Data manipulation and transformation with Pandas
•	Data cleaning and quality assessment
•	Exploratory Data Analysis (EDA)
•	Data aggregation and pivot tables
•	Time-series trend analysis
•	Business performance and profitability analysis
•	Data visualization using Matplotlib and Seaborn
•	Interpretation of analytical results
•	Data-driven business recommendations
### Future Improvements
Potential extensions of this project include:
•	Product-level sales and profitability analysis.
•	Customer segmentation and purchasing behavior analysis.
•	Customer satisfaction and retention analysis.
•	More detailed statistical analysis of discount effectiveness.
•	Development of interactive dashboards for business performance monitoring.
## Conclusion
This project demonstrates the application of Python and Pandas to transform retail transaction data into actionable business insights.
By combining data preparation, exploratory analysis, and visualization, the project highlights how analytical techniques can support the evaluation of revenue performance, profitability, and sales channel effectiveness.
The findings reinforce the importance of evaluating business growth alongside profitability and demonstrate the value of data analysis in supporting informed business decisions.

