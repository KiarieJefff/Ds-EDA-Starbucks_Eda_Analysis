"""
README Plots Generator
Creates all plots required for the README.md file based on the Starbucks EDA analysis.
"""

import sys
sys.path.append('.')
from data_utils import load_data, create_datetime_features, get_summary_statistics
from visualization_utils import (setup_plot_style, create_subplot_grid, plot_pie_chart, 
                               plot_bar_chart, plot_line_chart, plot_histogram, 
                               plot_box_plot, plot_heatmap, plot_scatter, save_visualization, finalize_plot)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

def generate_all_readme_plots():
    """Generate all plots required for README.md"""
    
    # Load and prepare data
    print("Loading data...")
    df = load_data()
    df = create_datetime_features(df)
    setup_plot_style()
    
    # 1. Customer Demographics Plots
    print("Generating Customer Demographics plots...")
    fig, axes = create_subplot_grid(2, 2, title='Customer Demographics Analysis')
    
    # Age Group Distribution
    age_counts = df['customer_age_group'].value_counts()
    plot_pie_chart(axes[0,0], age_counts, 'Customer Age Groups')
    
    # Gender Distribution
    gender_counts = df['customer_gender'].value_counts()
    plot_pie_chart(axes[0,1], gender_counts, 'Customer Gender')
    
    # Rewards Member Status
    rewards_counts = df['is_rewards_member'].value_counts()
    rewards_labels = ['Non-Member', 'Member']
    rewards_data = pd.Series([rewards_counts.get(False, 0), rewards_counts.get(True, 0)], index=rewards_labels)
    plot_pie_chart(axes[1,0], rewards_data, 'Rewards Membership')
    
    # Geographic Distribution
    region_counts = df['region'].value_counts()
    plot_bar_chart(axes[1,1], region_counts.index, region_counts.values, 
                   'Orders by Region', 'Region', 'Number of Orders', rotation=45)
    
    save_visualization(fig, 'readme_customer_demographics.png')
    finalize_plot(fig)
    
    # 2. Ordering Patterns Plots
    print("Generating Ordering Patterns plots...")
    fig, axes = create_subplot_grid(2, 3, title='Ordering Patterns Analysis')
    
    # Peak Hours
    hour_counts = df['hour'].value_counts().sort_index()
    plot_line_chart(axes[0,0], hour_counts.index, hour_counts.values, 
                   'Orders by Hour of Day', 'Hour', 'Number of Orders')
    
    # Peak Days
    day_order = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    day_counts = df['day_of_week'].value_counts().reindex(day_order)
    plot_bar_chart(axes[0,1], day_counts.index, day_counts.values, 
                   'Orders by Day of Week', 'Day', 'Number of Orders', palette='viridis')
    
    # Peak Months (Seasonal)
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    month_counts = df['month_name'].value_counts().reindex(month_order)
    plot_bar_chart(axes[0,2], month_counts.index, month_counts.values, 
                   'Orders by Month', 'Month', 'Number of Orders', rotation=45, palette='plasma')
    
    # Channel Preferences
    channel_counts = df['order_channel'].value_counts()
    plot_bar_chart(axes[1,0], channel_counts.index, channel_counts.values, 
                   'Order Channel Preferences', 'Channel', 'Number of Orders', rotation=45)
    
    # Regional Variations
    regional_hourly = df.groupby(['region', 'hour']).size().unstack(fill_value=0)
    regional_avg = regional_hourly.mean(axis=1).sort_values(ascending=False)
    plot_bar_chart(axes[1,1], regional_avg.index, regional_avg.values, 
                   'Average Orders by Region', 'Region', 'Average Orders', rotation=45)
    
    # Store Location Types
    location_counts = df['store_location_type'].value_counts()
    plot_pie_chart(axes[1,2], location_counts, 'Store Location Types')
    
    save_visualization(fig, 'readme_ordering_patterns.png')
    finalize_plot(fig)
    
    # 3. Product Preferences Plots
    print("Generating Product Preferences plots...")
    fig, axes = create_subplot_grid(2, 3, title='Product Preferences Analysis')
    
    # Most Popular Drink Categories
    drink_counts = df['drink_category'].value_counts()
    plot_bar_chart(axes[0,0], drink_counts.index, drink_counts.values, 
                   'Popular Drink Categories', 'Category', 'Number of Orders', rotation=45)
    
    # Customization Patterns
    custom_counts = df['num_customizations'].value_counts().sort_index()
    plot_bar_chart(axes[0,1], custom_counts.index, custom_counts.values, 
                   'Customization Patterns', 'Number of Customizations', 'Number of Orders')
    
    # Food Item Pairing
    food_counts = df['has_food_item'].value_counts()
    food_labels = ['No Food', 'With Food']
    food_data = pd.Series([food_counts.get(False, 0), food_counts.get(True, 0)], index=food_labels)
    plot_pie_chart(axes[0,2], food_data, 'Food Item Pairing')
    
    # Drink Category by Channel
    drink_channel = pd.crosstab(df['drink_category'], df['order_channel'])
    drink_channel_pct = drink_channel.div(drink_channel.sum(axis=1), axis=0) * 100
    plot_heatmap(axes[1,0], drink_channel_pct, 'Drink Category by Channel', 
                'Channel', 'Drink Category', cmap='YlOrRd')
    
    # Customizations vs Spend
    custom_spend = df.groupby('num_customizations')['total_spend'].mean()
    plot_line_chart(axes[1,1], custom_spend.index, custom_spend.values, 
                   'Spend by Customizations', 'Customizations', 'Average Spend ($)', color='purple')
    
    # Food vs No Food Spend
    food_spend = df.groupby('has_food_item')['total_spend'].mean()
    food_labels = ['No Food', 'With Food']
    food_values = [food_spend.get(False, 0), food_spend.get(True, 0)]
    plot_bar_chart(axes[1,2], food_labels, food_values, 
                   'Average Spend by Food Item', 'Food Item', 'Average Spend ($)', palette=['lightcoral', 'lightblue'])
    
    save_visualization(fig, 'readme_product_preferences.png')
    finalize_plot(fig)
    
    # 4. Financial Performance Plots
    print("Generating Financial Performance plots...")
    fig, axes = create_subplot_grid(2, 3, title='Financial Performance Analysis')
    
    # Average Order Values by Customer Segment
    rewards_spend = df.groupby('is_rewards_member')['total_spend'].mean()
    rewards_labels = ['Non-Member', 'Member']
    rewards_values = [rewards_spend.get(False, 0), rewards_spend.get(True, 0)]
    plot_bar_chart(axes[0,0], rewards_labels, rewards_values, 
                   'Avg Order by Rewards Status', 'Rewards Member', 'Average Spend ($)', palette=['red', 'green'])
    
    # Spending Patterns by Channel
    channel_spend = df.groupby('order_channel')['total_spend'].mean()
    plot_bar_chart(axes[0,1], channel_spend.index, channel_spend.values, 
                   'Avg Spend by Channel', 'Channel', 'Average Spend ($)', rotation=45)
    
    # Spending Patterns by Region
    region_spend = df.groupby('region')['total_spend'].mean()
    plot_bar_chart(axes[0,2], region_spend.index, region_spend.values, 
                   'Avg Spend by Region', 'Region', 'Average Spend ($)', rotation=45)
    
    # Cart Size Distribution
    plot_histogram(axes[1,0], df['cart_size'], 'Cart Size Distribution', 
                  'Cart Size', 'Frequency', color='lightgreen')
    
    # Cart Size vs Total Spend Correlation
    cart_spend_corr = df.groupby('cart_size')['total_spend'].mean()
    plot_line_chart(axes[1,1], cart_spend_corr.index, cart_spend_corr.values, 
                   'Spend vs Cart Size', 'Cart Size', 'Average Spend ($)', color='darkgreen')
    
    # Spend Distribution
    plot_histogram(axes[1,2], df['total_spend'], 'Total Spend Distribution', 
                  'Total Spend ($)', 'Frequency', color='skyblue', bins=20)
    
    save_visualization(fig, 'readme_financial_performance.png')
    finalize_plot(fig)
    
    # 5. Operational Excellence Plots
    print("Generating Operational Excellence plots...")
    fig, axes = create_subplot_grid(2, 3, title='Operational Excellence Analysis')
    
    # Fulfillment Time Analysis
    plot_histogram(axes[0,0], df['fulfillment_time_min'], 'Fulfillment Time Distribution', 
                  'Fulfillment Time (min)', 'Frequency', color='orange')
    
    # Customer Satisfaction Drivers
    satisfaction_counts = df['customer_satisfaction'].value_counts().sort_index()
    plot_bar_chart(axes[0,1], satisfaction_counts.index, satisfaction_counts.values, 
                   'Customer Satisfaction Distribution', 'Satisfaction Score', 'Number of Orders', palette='RdYlGn')
    
    # Channel Performance Comparison
    channel_performance = df.groupby('order_channel').agg({
        'customer_satisfaction': 'mean',
        'fulfillment_time_min': 'mean'
    })
    
    # Create dual axis plot for channel performance
    ax1 = axes[0,2]
    ax2 = ax1.twinx()
    
    x_pos = np.arange(len(channel_performance))
    bars1 = ax1.bar(x_pos - 0.2, channel_performance['customer_satisfaction'], 0.4, 
                    label='Satisfaction', color='green', alpha=0.7)
    bars2 = ax2.bar(x_pos + 0.2, channel_performance['fulfillment_time_min'], 0.4, 
                    label='Fulfillment Time', color='red', alpha=0.7)
    
    ax1.set_xlabel('Channel')
    ax1.set_ylabel('Satisfaction Score', color='green')
    ax2.set_ylabel('Fulfillment Time (min)', color='red')
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(channel_performance.index, rotation=45)
    ax1.set_title('Channel Performance Comparison')
    ax1.legend(loc='upper left')
    ax2.legend(loc='upper right')
    
    # Satisfaction vs Fulfillment Time
    plot_box_plot(axes[1,0], 'customer_satisfaction', 'fulfillment_time_min', df, 
                 'Fulfillment Time by Satisfaction', 'Satisfaction Score', 'Fulfillment Time (min)')
    
    # Regional Satisfaction
    region_sat = df.groupby('region')['customer_satisfaction'].mean()
    plot_bar_chart(axes[1,1], region_sat.index, region_sat.values, 
                   'Avg Satisfaction by Region', 'Region', 'Average Satisfaction', rotation=45)
    
    # Satisfaction by Drink Category
    drink_sat = df.groupby('drink_category')['customer_satisfaction'].mean().sort_values(ascending=False)
    plot_bar_chart(axes[1,2], drink_sat.index, drink_sat.values, 
                   'Avg Satisfaction by Drink Category', 'Drink Category', 'Average Satisfaction', rotation=45)
    
    save_visualization(fig, 'readme_operational_excellence.png')
    finalize_plot(fig)
    
    print("All README plots generated successfully!")
    print("Files saved to images/ directory:")
    print("- readme_customer_demographics.png")
    print("- readme_ordering_patterns.png")
    print("- readme_product_preferences.png")
    print("- readme_financial_performance.png")
    print("- readme_operational_excellence.png")

if __name__ == "__main__":
    generate_all_readme_plots()
