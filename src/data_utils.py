"""
Data utility functions for Starbucks EDA analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

def load_data(data_path=None):
    """
    Load the Starbucks customer ordering patterns dataset.
    
    Args:
        data_path (str): Path to the CSV file. If None, uses default path.
    
    Returns:
        pd.DataFrame: Loaded dataset
    """
    if data_path is None:
        # Default path relative to notebook directory
        notebook_dir = os.getcwd()
        data_path = os.path.join('..', 'data', 'starbucks_customer_ordering_patterns.csv')
    
    return pd.read_csv(data_path)

def create_datetime_features(df):
    """
    Create datetime-based features from order_date and order_time columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with added datetime features
    """
    df = df.copy()
    df['order_datetime'] = pd.to_datetime(df['order_date'] + ' ' + df['order_time'])
    df['hour'] = df['order_datetime'].dt.hour
    df['month'] = df['order_datetime'].dt.month
    df['month_name'] = df['order_datetime'].dt.month_name()
    df['day_of_year'] = df['order_datetime'].dt.dayofyear
    df['week_of_year'] = df['order_datetime'].dt.isocalendar().week
    
    return df

def get_summary_statistics(df):
    """
    Generate comprehensive summary statistics for the dataset.
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        dict: Dictionary containing various summary statistics
    """
    summary = {
        'dataset_info': {
            'shape': df.shape,
            'total_orders': len(df),
            'unique_customers': df['customer_id'].nunique(),
            'unique_stores': df['store_id'].nunique(),
            'date_range': {
                'start': df['order_date'].min(),
                'end': df['order_date'].max()
            }
        },
        'financial_metrics': {
            'total_revenue': df['total_spend'].sum(),
            'avg_order_value': df['total_spend'].mean(),
            'median_order_value': df['total_spend'].median(),
            'avg_cart_size': df['cart_size'].mean()
        },
        'customer_metrics': {
            'avg_orders_per_customer': len(df) / df['customer_id'].nunique(),
            'rewards_member_rate': df['is_rewards_member'].mean(),
            'avg_satisfaction': df['customer_satisfaction'].mean()
        },
        'operational_metrics': {
            'avg_fulfillment_time': df['fulfillment_time_min'].mean(),
            'peak_hour': df['order_datetime'].dt.hour.mode().iloc[0] if 'order_datetime' in df.columns else None
        }
    }
    
    return summary

def create_correlation_matrix(df, exclude_cols=None):
    """
    Create a correlation matrix for numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
        exclude_cols (list): Columns to exclude from correlation analysis
    
    Returns:
        pd.DataFrame: Correlation matrix
    """
    if exclude_cols is None:
        exclude_cols = ['customer_id', 'order_id', 'store_id']
    
    # Select only numerical columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    numeric_cols = [col for col in numeric_cols if col not in exclude_cols]
    
    return df[numeric_cols].corr()

def save_visualization(fig, filename, directory='../images'):
    """
    Save a matplotlib figure to the images directory.
    
    Args:
        fig: Matplotlib figure object
        filename (str): Name of the file to save
        directory (str): Directory path to save the image
    """
    # Create directory if it doesn't exist
    os.makedirs(directory, exist_ok=True)
    
    # Save the figure
    filepath = os.path.join(directory, filename)
    fig.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"Visualization saved to: {filepath}")

def format_currency(amount):
    """
    Format a number as currency.
    
    Args:
        amount (float): Amount to format
    
    Returns:
        str: Formatted currency string
    """
    return f"${amount:,.2f}"

def create_customer_segments(df):
    """
    Create customer segments based on ordering behavior.
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with customer segments
    """
    customer_stats = df.groupby('customer_id').agg({
        'total_spend': ['sum', 'mean', 'count'],
        'customer_satisfaction': 'mean',
        'is_rewards_member': 'first',
        'customer_age_group': 'first',
        'customer_gender': 'first'
    }).round(2)
    
    # Flatten column names
    customer_stats.columns = ['_'.join(col).strip() for col in customer_stats.columns]
    
    # Create segments based on total spend and order frequency
    customer_stats['segment'] = 'Regular'
    customer_stats.loc[customer_stats['total_spend_sum'] > customer_stats['total_spend_sum'].quantile(0.8), 'segment'] = 'High Value'
    customer_stats.loc[customer_stats['total_spend_count'] > customer_stats['total_spend_count'].quantile(0.8), 'segment'] = 'Frequent'
    customer_stats.loc[(customer_stats['total_spend_sum'] > customer_stats['total_spend_sum'].quantile(0.8)) & 
                       (customer_stats['total_spend_count'] > customer_stats['total_spend_count'].quantile(0.8)), 'segment'] = 'VIP'
    
    return customer_stats
