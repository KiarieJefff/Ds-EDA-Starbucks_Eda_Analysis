"""
Visualization utilities for Starbucks EDA analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional, List, Tuple

def setup_plot_style(style='seaborn-v0_8', palette='husl'):
    """
    Set up the plotting style and color palette.
    
    Args:
        style (str): Matplotlib style to use
        palette (str): Seaborn color palette to use
    """
    plt.style.use(style)
    sns.set_palette(palette)

def create_subplot_grid(n_rows: int, n_cols: int, figsize: Tuple[int, int] = (18, 12), 
                       title: Optional[str] = None) -> Tuple[plt.Figure, np.ndarray]:
    """
    Create a standardized subplot grid.
    
    Args:
        n_rows (int): Number of rows
        n_cols (int): Number of columns
        figsize (tuple): Figure size
        title (str): Overall title for the subplots
    
    Returns:
        tuple: Figure and axes objects
    """
    fig, axes = plt.subplots(n_rows, n_cols, figsize=figsize)
    
    if title:
        fig.suptitle(title, fontsize=16, fontweight='bold')
    
    # Handle single subplot case
    if n_rows == 1 and n_cols == 1:
        axes = np.array([axes])
    elif n_rows == 1 or n_cols == 1:
        axes = axes.reshape(-1)
    
    return fig, axes

def plot_pie_chart(ax, data: pd.Series, title: str, startangle: int = 90):
    """
    Create a standardized pie chart.
    
    Args:
        ax: Matplotlib axis
        data: Pandas Series with value counts
        title: Chart title
        startangle: Starting angle for the pie chart
    """
    ax.pie(data.values, labels=data.index, autopct='%1.1f%%', startangle=startangle)
    ax.set_title(title)

def plot_bar_chart(ax, x_data, y_data, title: str, xlabel: str, ylabel: str, 
                  rotation: int = 0, palette: Optional[str] = None):
    """
    Create a standardized bar chart.
    
    Args:
        ax: Matplotlib axis
        x_data: X-axis data
        y_data: Y-axis data
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        rotation: Rotation angle for x-axis labels
        palette: Color palette to use
    """
    if palette:
        sns.barplot(x=x_data, y=y_data, ax=ax, palette=palette)
    else:
        sns.barplot(x=x_data, y=y_data, ax=ax)
    
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis='x', rotation=rotation)

def plot_line_chart(ax, x_data, y_data, title: str, xlabel: str, ylabel: str, 
                   marker: bool = True, color: Optional[str] = None, grid: bool = True):
    """
    Create a standardized line chart.
    
    Args:
        ax: Matplotlib axis
        x_data: X-axis data
        y_data: Y-axis data
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        marker: Whether to add markers
        color: Line color
        grid: Whether to show grid
    """
    if marker:
        sns.lineplot(x=x_data, y=y_data, ax=ax, marker='o', color=color)
    else:
        sns.lineplot(x=x_data, y=y_data, ax=ax, color=color)
    
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    
    if grid:
        ax.grid(True, alpha=0.3)

def plot_histogram(ax, data: pd.Series, title: str, xlabel: str, ylabel: str, 
                 bins: int = 30, kde: bool = True, color: Optional[str] = None):
    """
    Create a standardized histogram.
    
    Args:
        ax: Matplotlib axis
        data: Data to plot
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        bins: Number of bins
        kde: Whether to show KDE curve
        color: Histogram color
    """
    sns.histplot(data, bins=bins, kde=kde, ax=ax, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

def plot_box_plot(ax, x_data: str, y_data: str, data: pd.DataFrame, 
                 title: str, xlabel: str, ylabel: str, palette: Optional[str] = None):
    """
    Create a standardized box plot.
    
    Args:
        ax: Matplotlib axis
        x_data: Column name for x-axis
        y_data: Column name for y-axis
        data: DataFrame containing the data
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        palette: Color palette to use
    """
    if palette:
        sns.boxplot(x=x_data, y=y_data, data=data, ax=ax, palette=palette)
    else:
        sns.boxplot(x=x_data, y=y_data, data=data, ax=ax)
    
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

def plot_heatmap(ax, data: pd.DataFrame, title: str, xlabel: str, ylabel: str, 
                cmap: str = 'YlOrRd', annot: bool = False, fmt: str = 'd'):
    """
    Create a standardized heatmap.
    
    Args:
        ax: Matplotlib axis
        data: Data for heatmap
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        cmap: Colormap
        annot: Whether to annotate cells
        fmt: Format for annotations
    """
    sns.heatmap(data, ax=ax, cmap=cmap, annot=annot, fmt=fmt)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

def plot_scatter(ax, x_data: str, y_data: str, data: pd.DataFrame, 
                title: str, xlabel: str, ylabel: str, alpha: float = 0.6):
    """
    Create a standardized scatter plot.
    
    Args:
        ax: Matplotlib axis
        x_data: Column name for x-axis
        y_data: Column name for y-axis
        data: DataFrame containing the data
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        alpha: Point transparency
    """
    sns.scatterplot(x=x_data, y=y_data, data=data, ax=ax, alpha=alpha)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

def finalize_plot(fig, tight_layout: bool = True, show: bool = True):
    """
    Finalize and display/save the plot.
    
    Args:
        fig: Matplotlib figure
        tight_layout: Whether to apply tight layout
        show: Whether to show the plot
    """
    if tight_layout:
        plt.tight_layout()
    
    if show:
        plt.show()

def create_stacked_bar_chart(ax, data: pd.DataFrame, title: str, xlabel: str, 
                           ylabel: str, colors: List[str], rotation: int = 45):
    """
    Create a stacked bar chart.
    
    Args:
        ax: Matplotlib axis
        data: DataFrame for stacked bar chart
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        colors: List of colors for stacks
        rotation: Rotation angle for x-axis labels
    """
    data.plot(kind='bar', stacked=True, ax=ax, color=colors)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis='x', rotation=rotation)

def save_visualization(fig, filename: str, directory: str = '../images'):
    """
    Save a matplotlib figure to the images directory.
    
    Args:
        fig: Matplotlib figure object
        filename: Name of the file to save
        directory: Directory path to save the image
    """
    import os
    # Create directory if it doesn't exist
    os.makedirs(directory, exist_ok=True)
    
    # Save the figure
    filepath = os.path.join(directory, filename)
    fig.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"Visualization saved to: {filepath}")
