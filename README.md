# Starbucks Customer Ordering Patterns - EDA Analysis

![Starbucks Logo](images/starbucks.jpg)

A comprehensive exploratory data analysis of Starbucks customer ordering patterns to uncover insights about customer behavior, preferences, and operational performance.

## 📊 Project Overview

This project analyzes 100K+ Starbucks orders to identify patterns in:
- Customer demographics and preferences
- Time-based ordering patterns
- Product preferences and customization trends
- Spending patterns and cart analysis
- Channel and location performance
- Customer satisfaction and fulfillment metrics

## 📁 Project Structure

```
starbucks_eda_analysis/
├── data/
│   └── starbucks_customer_ordering_patterns.csv  # Raw dataset (100K records)
├── notebooks/
│   └── starbucks_eda_analysis.ipynb              # Main EDA analysis
├── src/                                          # Utility functions (if needed)
├── images/                                       # Generated visualizations
├── reports/                                      # Exported reports and summaries
├── requirements.txt                              # Python dependencies
└── README.md                                     # This file
```

## 🛠️ Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd starbucks_eda_analysis
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Launch Jupyter Notebook:
```bash
jupyter notebook notebooks/starbucks_eda_analysis.ipynb
```

## 📋 Dataset Features

The dataset contains the following columns:
- **Customer Info**: `customer_id`, `customer_age_group`, `customer_gender`, `is_rewards_member`
- **Order Details**: `order_id`, `order_date`, `order_time`, `day_of_week`, `order_channel`
- **Store Info**: `store_id`, `store_location_type`, `region`
- **Order Characteristics**: `cart_size`, `num_customizations`, `drink_category`, `has_food_item`, `order_ahead`
- **Performance Metrics**: `total_spend`, `fulfillment_time_min`, `customer_satisfaction`

## 🎯 Key Insights

### Customer Demographics
- Distribution across age groups and genders
- Rewards program adoption rates
- Geographic and location type preferences

![Customer Demographics Analysis](images/readme_customer_demographics.png)

### Ordering Patterns
- Peak hours, days, and seasons
- Channel preferences (Drive-Thru, Mobile App, Kiosk, In-Store)
- Regional variations in ordering behavior

![Ordering Patterns Analysis](images/readme_ordering_patterns.png)

### Product Preferences
- Most popular drink categories
- Customization patterns
- Food item pairing trends

![Product Preferences Analysis](images/readme_product_preferences.png)

### Financial Performance
- Average order values by customer segment
- Spending patterns across channels and regions
- Cart size and correlation with total spend

![Financial Performance Analysis](images/readme_financial_performance.png)

### Operational Excellence
- Fulfillment time analysis
- Customer satisfaction drivers
- Channel performance comparison

![Operational Excellence Analysis](images/readme_operational_excellence.png)

## 📈 Business Recommendations

Based on the EDA analysis, this project provides actionable recommendations for:

1. **Marketing Strategy**: Targeted campaigns for different customer segments
2. **Product Optimization**: Menu improvements and bundling strategies
3. **Channel Enhancement**: Improving customer experience across ordering channels
4. **Operational Efficiency**: Fulfillment time optimization and staffing strategies
5. **Geographic Expansion**: Regional growth opportunities

## 🔧 Technical Stack

- **Data Analysis**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Environment**: Jupyter Notebook
- **Python Version**: 3.8+

## 📊 Analysis Sections

The main notebook includes the following analysis sections:

1. **Data Quality Assessment**: Missing values, data types, basic statistics
2. **Customer Demographics Analysis**: Age, gender, membership, geographic distribution
3. **Time-based Patterns**: Hourly, daily, monthly ordering trends
4. **Product Preferences**: Drink categories, customizations, food pairings
5. **Spending Analysis**: Order values, cart sizes, customer segment spending
6. **Channel Performance**: Ordering channel efficiency and satisfaction
7. **Customer Satisfaction**: Ratings, fulfillment times, improvement areas
8. **Business Recommendations**: Actionable insights with priority matrix

## 🚀 Usage

### Run Complete Analysis
Run the notebook cells sequentially to:
1. Load and explore the dataset
2. Generate comprehensive visualizations
3. Extract key insights and statistics
4. Review business recommendations

### Generate README Plots
To regenerate all plots used in this README:
```bash
cd src
python readme_plots.py
```
This will create all 5 visualization files in the `images/` directory:
- `readme_customer_demographics.png`
- `readme_ordering_patterns.png` 
- `readme_product_preferences.png`
- `readme_financial_performance.png`
- `readme_operational_excellence.png`

## 📝 Notes

- The dataset contains synthetic data for demonstration purposes
- All monetary values are in USD
- Customer satisfaction ratings are on a 1-5 scale
- Fulfillment times are measured in minutes

## 🤝 Contributing

Feel free to submit issues, enhancement requests, or pull requests to improve this analysis.

## 📄 License

This project is open source and available under the MIT License.
