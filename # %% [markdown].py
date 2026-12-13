# %% [markdown]
# ### <span style="color:yellow">Data Analysis with Python and Pandas</span>
# ### <span style="color:yellow">Exploring the Sales Transactions Dataset</span>

# ### * <span style="color:blue">Date: November 2026</span>
# 

# %% [markdown]
# ### <span style="color:#00FF00">README</span>
# ### **Before starting execution this project**
# #### **Installation of Required Libraries**
# 
# * Before executing the project, make sure to install the required Python libraries: Pandas, Seaborn, and Matplotlib.
# 
# * Run the following command in your Visual Studio Code.
# 
#     !pip install pandas seaborn matplotlib
# 
# * In the other hand for Jupyter notebook we can install all this modules from Anaconda environments.
# 
# * <span style="color:#00FF00">README</span>, section will accompany this project and provide descriptions of specific sections, including explanations of the analysis and conclusions drawn from individial plots or Figures.
# 
# #### **Project Analysis Structure**
# 
# Each analysis is divided into sections. Each section follows a consistent structure that includes Data Preparation, Data Analysis and Visualization, Insights, and Conclusion.
# 
# #### **The project is organized into the following four sections (Analysis):**
# 
# * Section A: Sales Trends Analysis
# 
# * Section B: Profit Margin Analysis
# 
# * Section C: Discount Percentage and Profit Margin Analysis
# 
# * Section D: Sales Channels Analysis
# 
# * Section E: Sales vs Channel trend Analysis 2022-2025
# 
# #### <span style="color:Orange">NOTE:</span>
# 
# * after each plot(Figure) I add 'Insights & Conclusion' as <span style="color:Orange">README: Insights & Conclusion</span>

# %%
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# %% [markdown]
# ###  <span style="color:red">Part 1: Data Selection</span>
# <span style="color:#00FF00">README</span>
# 
# **Dataset source link [Click here](https://www.kaggle.com/datasets/danielsowah123/retail-sales-dataset)**
# 
# **1. Dataset Description and Context:**
# 
# The selected dataset, Sales Transactions 2022–2025, provides information about customers, products, sales, transactions, payment methods, order status, shipping, returns, and business profitability.
# It also contains geographical information from six countries, including Canada, the United States, the United Kingdom, Germany, France, and Australia.
# This dataset provides an opportunity to analyze business performance, understand customer purchasing behavior, identify sales trends, and evaluate profitability.
# 
# **2. Why I Chose This Dataset and Questions to Explore:**
# 
# I chose this dataset because sales analysis plays an important role in business decision-making. By exploring historical sales data, I can apply data visualization techniques to identify patterns, evaluate business performance, and identify opportunities for improvement. Based on an initial overview of the dataset, I identified the following questions to explore, due the time frame to develop this project, I select three of the questions below:
# 1)	**Sales Trends:** How have sales and profits changed over the years?
# 2)	**Sales Channels:** Which sales channels perform best, such as online sales and retail stores?
# 3)	**Discounts and Profitability:** How do discounts affect sales and profitability?.
# 

# %% [markdown]
# ###  <span style="color:red">Part 2: Data Acquisition</span>
# <span style="color:#00FF00">README</span>
# 
# For this analysis, I will use the downloaded file Sales_transactions_2022_2025.csv, which is located in the same folder as the Jupyter Notebook file, FinalProject_Paolo_Ignacio.ipynb.

# %%
sales_df = pd.read_csv('Sales_transactions_2022_2025.csv')

# %%
sales_df

# %% [markdown]
# ###  <span style="color:red">Part 3: Data Cleaning</span>

# %%
sales_df.info()

# %%
# this section allows us to see all the columns, for better assesment.
with pd.option_context(
        'display.max_rows', 2,
        'display.max_columns', None):
    display(sales_df)

# %%
# Checking column by column for some columns to be analyze.
sales_df[sales_df['Return_Reason'].isna()]

# %%
sales_df.isnull().sum()

# %%
sales_df.isnull().sum().sum()

# %%
sales_df.shape

# %%
sales_df.nunique()

# %%
sales_df.apply(pd.unique)

# %% [markdown]
# <span style="color:#00FF00">README</span>
# 
# **Cleaning Analysis**
# 1) After the previous analysis I will drop the following columns, I am not using for my analysis, plus the columns that have high volume of missing values:
# * Promotion_Code
# * Customer_Rating
# * Inventory_Level
# * Customer_Name
# * Return_Reason
# * Sales_Representative
# 
# 2) Then I will drop all missing values:
# for example there are a litlle over 200 nulls in Customer_age, since I am using this columns for my analysis.
# 
# 3) checking for duplicates: I found 41, after research they are found in Transaction_ID, testing some of them to make sure they are real duplicate, I figure, that they are excataly the same row, for thsi reason I have decide to delete those duplicates. 
# 
# 
# 

# %% [markdown]
# ### 3.1 droping columns

# %%
# Create a copy of the original dataset
sales_df_cleaned =sales_df.copy()
# Drop the selected columns
sales_df_cleaned = sales_df_cleaned.drop(
    columns=[
        'Promotion_Code',
        'Customer_Rating',
        'Inventory_Level',
        'Customer_Name',
        'Return_Reason',
        'Sales_Representative'
    ]
)

# %%
sales_df_cleaned.shape

# %% [markdown]
# ### 3.2 droping missing values

# %%
sales_df_cleaned = sales_df_cleaned.dropna()

# %%
sales_df_cleaned.info()

# %%
# this line check the total of missing values
sales_df_cleaned.isnull().sum().sum()

# %%
sales_df_cleaned.shape

# %% [markdown]
# ### 3.3 checking for duplicates

# %%
# Count duplicate rows
duplicate_count = sales_df_cleaned.duplicated().sum()
print("Total duplicate rows:", duplicate_count)

# %%
# Displaying all duplicate rows 
duplicates = sales_df_cleaned[sales_df_cleaned.duplicated(keep=False)]
display(duplicates)

# %%
# Selecting all rows with the specified Transaction_ID
# T02000746, T02000019
selected_rows = sales_df_cleaned[
    sales_df_cleaned['Transaction_ID'] == 'T02000929'
]
# Displaying the results
display(selected_rows)

# %%
# Remove duplicate rows, keeping the first occurrence
sales_df_cleaned = sales_df_cleaned.drop_duplicates()


# %%
# Counting duplicate rows
duplicate_count = sales_df_cleaned.duplicated().sum()
print("Total duplicate rows:", duplicate_count)

# %%
sales_df_cleaned.shape

# %% [markdown]
# ### 3.4 changing object to date type to the columns

# %%
# Convert Order_Date from object to datetime
sales_df_cleaned['Order_Date'] = pd.to_datetime(
    sales_df_cleaned['Order_Date']
)

# %%
# Convert Order_Date from object to datetime
sales_df_cleaned['Order_Time'] = pd.to_datetime(
    sales_df_cleaned['Order_Time']
)

# %%
sales_df_cleaned.info()

# %% [markdown]
# <span style="color:#00FF00">README</span>
# 
# **Data Cleaned**
# 
# - At this stage I have finished with cleaning the data, some of the columns still are not playing a roll in my analysis, however they are for reference.
# 
# - for data prepartion section I will selecting group of columns according the respective analysis, by using Pandas tool.
# 
# - I will be working with another copy that now I will named sales_df_prepared.
# 

# %%
sales_df_prepared= sales_df_cleaned.copy()

# %% [markdown]
# ###  <span style="color:red">Part 4-5 and 6 per Section (Analysi) : Data Preparation, Data Analysis and Data Visualization</span>
# 

# %% [markdown]
# ### section A: Sales Trends Analysis

# %%
# Select columns for Sales Trends analysis
sales_trends = sales_df_prepared[
    [
        'Order_Year',
        'Order_Date',
        'Sales_Amount',
        'Cost_Amount',
        'Profit',
        'Quantity',
        'Discount_Percentage'  
    ]
].copy()

# Display the first five records
sales_trends.head()

# %%
# Calculate total sales by year
# Sales_Amount is the total sales, I used Order_Year, instead Order_Date,
# because it was already format as year.
annual_sales = sales_df_prepared.groupby('Order_Year').agg(
    Total_Sales=('Sales_Amount', 'sum')
).reset_index()

# Display annual sales
print(annual_sales)

# %% [markdown]
# ### Sales Trends visualization

# %%
plt.figure(figsize=(10, 5))

plt.plot(
    annual_sales['Order_Year'],
    annual_sales['Total_Sales'],
    marker='o',
    linewidth=2
)

# Add sales values above each point
for x, y in zip(
    annual_sales['Order_Year'],
    annual_sales['Total_Sales']
):
    plt.annotate(
        f'{y:,.0f}',
        (x, y),
        textcoords='offset points',
        xytext=(0, 10),
        ha='center',
        fontweight='bold',
        color='darkred',
        bbox=dict(
            boxstyle='round,pad=0.3',
            facecolor='lightyellow',
            edgecolor='gray',
            alpha=0.9
        )
    )

plt.title('Figure A: Annual Sales Revenue (2022–2025)')
plt.xlabel('Year')
plt.ylabel('Total Sales Revenue')
plt.xticks([2022, 2023, 2024, 2025])
plt.grid(True, alpha=0.3)
plt.ticklabel_format(axis='y', style='plain')
plt.tight_layout()
plt.show()

# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section A</span>
# 
# - Figure A illustrates the annual sales trends from 2022 to 2025. The line chart helps identify changes in sales over time. Overall, annual sales show an increasing trend from 2022 to 2025, despite declines in 2023 and 2024. 
# - Further investigation is needed to understand the reasons behind these decreases and identify the factors that may have influenced sales performance during those years.

# %% [markdown]
# ### section B: Profit Margin Analysis

# %%
# Create a DataFrame for Profit Margin Analysis
profit_margin_df = sales_df_prepared[['Order_Date', 'Sales_Amount', 'Profit', 'Order_Year']].copy()

# %%
# Calculate annual sales and profit
annual_profit = profit_margin_df.groupby('Order_Year').agg(
    Total_Sales=('Sales_Amount', 'sum'),
    Total_Profit=('Profit', 'sum')
).reset_index()

# Add new column and Calculate profit margin 
annual_profit['Profit_Margin (%)'] = (
    annual_profit['Total_Profit'] /
    annual_profit['Total_Sales']
) * 100

# Display results
annual_profit.round(2)

# %% [markdown]
# ### Profit Trends visualization

# %%
plt.figure(figsize=(10, 5))

# Create line chart using Seaborn
sns.lineplot(
    data=annual_profit,
    x='Order_Year',
    y='Profit_Margin (%)',
    marker='o',
    linewidth=2,
    color = 'red'
)

# Add percentage labels
for x, y in zip(
    annual_profit['Order_Year'],
    annual_profit['Profit_Margin (%)']
):
    plt.annotate(
        f'{y:.2f}%',
        (x, y),
        textcoords='offset points',
        xytext=(0, 15),
        ha='center',
        fontweight='bold',
        color='darkblue',
        bbox=dict(
            boxstyle='round,pad=0.3',
            facecolor='lightyellow',
            edgecolor='gray',
            alpha=0.9
        )
    )

# Chart formatting
plt.title('Figure B: Annual Profit Margin (2022–2025)')
plt.xlabel('Year')
plt.ylabel('Profit Margin (%)')

plt.xticks([2022, 2023, 2024, 2025])
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section B</span>
# 
# * From Figure-B The annual profit margin shows some fluctuations between 2022 and 2025. Overall, the profit margin remained relatively stable between 19.76% and 20.24%. 
# * Also, from Figure-A we can see that there is not correlation in the total sales and profit margin behaviour. 
# * To explore and asses the analysis with more accuracy, I will do more analysis, to see how the Discount-Percentage impact in this result.

# %% [markdown]
# ### section C: Discount Percentage and Profit Margin Analysis
# 

# %%
discount_profit = sales_df_prepared.loc[
    :,
    ['Order_Year','Order_Date', 'Sales_Amount', 'Profit', 'Discount_Percentage']
].copy()

annual_discount_profit = pd.pivot_table(
    discount_profit,
    index='Order_Year',
    values=['Sales_Amount', 'Profit', 'Discount_Percentage'],
    aggfunc={
        'Sales_Amount': 'sum',
        'Profit': 'sum',
        'Discount_Percentage': 'mean'
    }
).reset_index()

# Calculate profit margin
annual_discount_profit['Profit_Margin_%'] = (
    annual_discount_profit['Profit'] /
    annual_discount_profit['Sales_Amount']
) * 100

annual_discount_profit

# %%
# Create two subplots
fig, axes = plt.subplots(2, 1, figsize=(11, 9))

# Figure C: Average Discount Percentage
sns.lineplot(
    data=annual_discount_profit,
    x='Order_Year',
    y='Discount_Percentage',
    marker='o',
    markersize=8,
    linewidth=2.5,
    color='darkorange',
    ax=axes[0]
)

axes[0].set_title(
    'Figure C: Annual Average Discount Percentage (2022-2025)',
    fontsize=13,
    fontweight='bold'
)
axes[0].set_xlabel('Year')
axes[0].set_ylabel('Average Discount (%)')
axes[0].set_xticks([2022, 2023, 2024, 2025])
axes[0].grid(True, alpha=0.3)

# Figure D: Annual Profit Margin
sns.lineplot(
    data=annual_discount_profit,
    x='Order_Year',
    y='Profit_Margin_%',
    marker='o',
    markersize=8,
    linewidth=2.5,
    color='blue',
    ax=axes[1]
)

axes[1].set_title(
    'Figure D: Annual Profit Margin (2022-2025)',
    fontsize=13,
    fontweight='bold'
)
axes[1].set_xlabel('Year')
axes[1].set_ylabel('Profit Margin (%)')
axes[1].set_xticks([2022, 2023, 2024, 2025])
axes[1].grid(True, alpha=0.3)

# Add annotations to both plots
for ax, column in zip(
    axes,
    ['Discount_Percentage', 'Profit_Margin_%']
):
    for x, y in zip(
        annual_discount_profit['Order_Year'],
        annual_discount_profit[column]
    ):
        ax.annotate(
            f'{y:.2f}%',
            (x, y),
            textcoords='offset points',
            xytext=(0, 12),
            ha='center',
            fontsize=10,
            fontweight='bold',
            color='black',
            bbox=dict(
                boxstyle='round,pad=0.3',
                facecolor='lightyellow',
                edgecolor='gray',
                alpha=0.9
            )
        )

# Adjust spacing and display plots
plt.tight_layout()
plt.show()

# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section C</span>
# 
# * Figure C shows that the average discount increased overall from 2022 to 2025, while the profit margin decreased over the same period. However, this trend was not consistent every year.
# 
# * Figures C and D indicate an **inverse relationship** between the average discount percentage and the profit margin. In general, as discounts increased, profit margins tended to decrease.
# 
# * Based on the last two figures, **DISCOUNTS** may encourage customers to purchase more products, __potentially increasing sales volume.__ 
# 
# * In summary, although discounts can attract more customers and reduce profit margins, total sales increased over the same period. _This suggests that higher sales volume may help offset some of the reduction in profit margins._
# 

# %% [markdown]
# ### section D: Sales Channels Analysis

# %%
# Select the columns for sales channel analysis
sales_channel_df = sales_df[['Sales_Channel', 'Sales_Amount']].copy()

# Transform from wide to long format data, to facilitate analysis and 
# visualization of sales by channel
sales_channel_melted = sales_channel_df.melt(
    id_vars='Sales_Channel',
    value_vars='Sales_Amount',
    var_name='Sales_Metric',
    value_name='Sales_Amount_Value'
)

# Calculate total sales by sales channel and sort in ascending order.
total_sales = sales_channel_melted.groupby('Sales_Channel'
)['Sales_Amount_Value'].sum().sort_values(ascending=False)

total_sales.head()

# %% [markdown]
# ### Sales Channels Visualization

# %%

# Plot bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(
    total_sales.index,
    total_sales.values,
    width=0.45,
    color=['steelblue', 'seagreen', 'orange', 'indianred'],
    edgecolor='black',
    linewidth=0.7
)

# Add annotations above each bar
for bar in bars:
    height = bar.get_height()
    
    plt.annotate(
        f'${height / 1000000:.2f}M',
        xy=(bar.get_x() + bar.get_width() / 2, height),
        xytext=(0, 5),
        textcoords='offset points',
        ha='center',
        va='bottom',
        fontsize=10,
        color='darkred',
        fontweight='bold',
        bbox=dict(
            boxstyle='round,pad=0.3',
            facecolor='lightyellow',
            edgecolor='gray',
            alpha=0.9
        )
    )

plt.title('Figure E: Total Sales by Sales Channel')
plt.xlabel('Sales Channel')
plt.ylabel('Total Sales Amount (Million $)')

plt.xticks(rotation=15)
plt.tight_layout()
plt.show()


# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section D</span>
# 
# * Figure E illustrates the total sales generated by the four sales channels: 
#     - Online, 
#     - Retail Store, 
#     - B2B Portal, and 
#     - Phone Order.
# 
#     The results show that **online** is the **strongest-performing** sales channel in the period from 2022 to 2025.
# 
# * These findings suggest that the business should continue strengthening its online sales channel.
# 
# * In the following section I am going continue analyzing sales channel, by comparing ecah channel contribution,

# %% [markdown]
# ### section E: Sales vs Channel trend Analysis 2022-2025

# %%
# Calculate annual sales by channel
annual_channel_sales = (
    sales_df.groupby(['Order_Year', 'Sales_Channel'])['Sales_Amount']
    .sum()
    .reset_index()
)


# %% [markdown]
# ### Channels trend 2022-2025 Visualization

# %%

# Define consistent colors for each sales channel to ensure 
# they remain the same across different plots
channel_colors = {
    'Online': 'steelblue',
    'Retail Store': 'seagreen',
    'B2B Portal': 'orange',
    'Phone Order': 'indianred'
}

# Sort channels by total sales (highest to lowest), 
# so that the legend and lines in the plot are ordered accordingly
channel_order = (
    annual_channel_sales.groupby('Sales_Channel')['Sales_Amount']
    .sum()
    .sort_values(ascending=False)
    .index.tolist()
)

plt.figure(figsize=(12, 6))

ax = sns.lineplot(
    data=annual_channel_sales,
    x='Order_Year',
    y='Sales_Amount',
    hue='Sales_Channel',
    hue_order=channel_order,
    palette=channel_colors,
    marker='o',
    markersize=8,
    linewidth=2
)

# Add annotations 
for _, row in annual_channel_sales.iterrows():
    ax.annotate(
        f"${row['Sales_Amount']/1000000:.2f}M",
        (row['Order_Year'], row['Sales_Amount']),
        xytext=(0, 8),
        textcoords='offset points',
        ha='center',
        fontsize=8,
        bbox=dict(
            boxstyle='round,pad=0.3',
            facecolor='lightyellow',
            edgecolor='gray',
            alpha=0.9
        )
    )

plt.title('Figure F: Annual Sales Trends by Sales Channel (2022-2025)')
plt.xlabel('Year')
plt.ylabel('Total Sales (Million $)')

plt.xticks([2022, 2023, 2024, 2025])

# the following line formats the y-axis labels to display values in 
# millions with a dollar sign
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f'${x/1000000:.1f}M')
)

plt.legend(title='Sales Channel')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section E-1</span>
# 
# * Figure F illustrates the annual sales performance of the four sales channels between 2022 and 2025. Overall, the results show an upward trend in 2025 across all four channels, although some experienced fluctuations during the previous years.
# 
# * Overall, the results suggest that the company's sales growth is primarily driven by the **Online, Retail Store, and B2B Portal** channels.
# 
# * In contrast, the **Phone Order** channel remains relatively stable, with only slight increases in sales between 2022 and 2025.
# 
# * As shown in Figure E, the Online channel was the highest contributor to total sales. Figure F provides a closer look at the sales trends of all four channels over the period from 2022 to 2026, allowing us to compare their performance and identify changes in their contributions over time.
# 
# * In the following sub-section E-2, we will visualize contribution in percentage.
# 
# 

# %% [markdown]
# ### Channels pie-chart 2022-2025 Visualization

# %%
# Calculate total sales by channel, and sort in 
# descending order for pie chart visualization
channel_sales = (
    sales_df.groupby('Sales_Channel')['Sales_Amount']
    .sum()
    .sort_values(ascending=False)
)
# Match colors from Figures E and F
colors = [channel_colors[channel] for channel in channel_sales.index]

# Plot pie chart
plt.figure(figsize=(9, 7))

plt.pie(
    channel_sales.values,
    labels=channel_sales.index,
    colors=colors,
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.75,
    wedgeprops={'edgecolor': 'white', 'linewidth': 1}
)

plt.title('Figure G: Total Sales Contribution by Sales Channel')
plt.tight_layout()
plt.show()


# %% [markdown]
# ### <span style="color:Orange">README: Insights & Conclusion - section E-2</span>
# 
# * Figure G, presented as a pie chart, provides another perspective on the distribution of total sales across the different sales channels,The **Online** channel represents the largest contribution, accounting for **37.8%** of total sales. **Retail Store** is the second-largest contributor at **29.7%**, followed by **B2B Portal** at **25.8%**. Finally, **Phone Orders** account for only **6.7%** of total sales.
# 
# * Overall, the chart highlights the importance of the Online, Retail Store, and B2B Portal channels, which collectively contribute **93.3%** of the company's total sales.
# 

# %% [markdown]
# ### <span style="color:Orange">Summary</span>
# 
# **_Addressing the questions:_**
# 
# **1) Sales Trends: How have sales and profits changed over the years?**
# * The business experienced a challenging period between 2022 and 2024, with sales declining for two consecutive years. However, in 2025, total sales revenue increased significantly, reaching a four-year peak of $2,191,209 (Figure A). This suggests a positive recovery in overall sales performance.
# * Despite this revenue growth, profitability followed a different trend. The annual profit margin declined to 19.76% in 2025, representing the lowest level over the four-year period (Figure B).
# 
# **2) Sales Channels: Which sales channels perform best?**
# * The Online channel is the strongest sales channel, contributing approximately 37.8% of total revenue ($3.12 million) over the analyzed period (Figure G). This makes it the primary contributor to the company's overall sales performance.
# * The Retail Store channel ranks second, accounting for 29.7%, followed by the B2B Portal at 25.8%. These three channels collectively represent approximately 93.3% of total sales.
# * In contrast, the Phone Order channel is the smallest contributor, representing approximately 6.7% of total sales. Although its contribution is relatively low, it remains part of the company's overall sales distribution.
# 
# **3) Discounts and Profitability: How do discounts affect sales and profitability?**
# * The analysis suggests a possible relationship between the company's discounting strategies, increased Total sales, and declining profitability. 
# * Discounts may have encouraged customers to purchase more products, contributing to the significant increase in sales observed in 2025.
# * This may help explain why the company achieved its highest annual sales revenue in 2025 while simultaneously experiencing its lowest profit margin of 19.76% (Figure B).
# 
# 
# ![image.png](attachment:image.png)
# 
# 
# **_Recommendations:_**
# 
# - Continue investing in the Online channel to maintain its competitive position.
# - Explore opportunities to increase B2B sales through customer retention and business partnerships.
# - Evaluate the costs and benefits of maintaining the Phone Order channel, given its relatively small contribution.
# - Although discounting strategies may be effective in increasing sales volume and attracting customers, the business should carefully evaluate the advantages and disadvantages of its discounting strategies justifies the reduction in profit per sale.
# 
# **_Future Analysis:_**
# *	Product Performance: Which products generate the highest sales and profits?
# *	Customer Behavior: Are there differences in purchasing behavior among customer groups?
# *	Customer Satisfaction: What insights can be gained about customer relationships and satisfaction from the available data?

# %%



