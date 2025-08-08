"""
Vibe Plot - A matplotlib wrapper for creating misleading bar charts.

This module provides tools to create bar charts where the displayed values
are correct, but the visual representation (bar heights) are manipulated.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict, Union, Optional, Tuple
import random


class VibeBarChart:
    """
    A bar chart creator that displays correct values but manipulates bar heights.
    
    This class wraps matplotlib to create bar charts where the visual representation
    can be deliberately misleading while keeping the actual data values displayed
    correctly.
    """
    
    def __init__(self, figsize: Tuple[float, float] = (10, 6)):
        """
        Initialize the VibeBarChart.
        
        Args:
            figsize: Figure size as (width, height) in inches.
        """
        self.figsize = figsize
        self.fig = None
        self.ax = None
        
    def plot(self,
             categories: List[str],
             values: List[Union[int, float]],
             mode: str = 'random',
             target_category: Optional[str] = None,
             amplification: float = 2.0,
             title: str = '',
             xlabel: str = '',
             ylabel: str = '',
             color: Union[str, List[str]] = 'steelblue',
             show_values: bool = True,
             value_format: str = '{:.1f}',
             random_seed: Optional[int] = None) -> Tuple[plt.Figure, plt.Axes]:
        """
        Create a misleading bar chart with correct value labels.
        
        Args:
            categories: List of category names for the x-axis.
            values: List of actual values corresponding to each category.
            mode: 'random' for random bar heights, 'targeted' to favor a specific category,
                  'inverse' to invert the visual relationship, 'normal' for accurate display.
            target_category: Category to emphasize when mode='targeted'.
            amplification: How much to amplify the target category (default 2.0 = 2x height).
            title: Chart title.
            xlabel: X-axis label.
            ylabel: Y-axis label.
            color: Bar color(s). Can be a single color or list of colors.
            show_values: Whether to display the actual values on top of bars.
            value_format: Format string for displayed values.
            random_seed: Seed for reproducible random heights.
            
        Returns:
            Tuple of (figure, axes) objects.
        """
        if len(categories) != len(values):
            raise ValueError("Categories and values must have the same length")
            
        if random_seed is not None:
            random.seed(random_seed)
            np.random.seed(random_seed)
            
        # Calculate the manipulated heights
        if mode == 'random':
            heights = self._get_random_heights(len(values))
        elif mode == 'targeted':
            if target_category is None:
                raise ValueError("target_category must be specified when mode='targeted'")
            if target_category not in categories:
                raise ValueError(f"target_category '{target_category}' not found in categories")
            heights = self._get_targeted_heights(categories, target_category, amplification)
        elif mode == 'inverse':
            heights = self._get_inverse_heights(values)
        elif mode == 'normal':
            heights = self._normalize_values(values)
        else:
            raise ValueError(f"Invalid mode: {mode}. Choose from 'random', 'targeted', 'inverse', or 'normal'")
            
        # Create the plot
        self.fig, self.ax = plt.subplots(figsize=self.figsize)
        
        # Create bars with manipulated heights
        x_pos = np.arange(len(categories))
        bars = self.ax.bar(x_pos, heights, color=color)
        
        # Set labels and title
        self.ax.set_xticks(x_pos)
        self.ax.set_xticklabels(categories)
        self.ax.set_xlabel(xlabel)
        self.ax.set_ylabel(ylabel)
        self.ax.set_title(title)
        
        # Add the actual values as text on top of bars
        if show_values:
            for i, (bar, value) in enumerate(zip(bars, values)):
                height = bar.get_height()
                self.ax.text(bar.get_x() + bar.get_width()/2., height,
                           value_format.format(value),
                           ha='center', va='bottom')
                           
        # Remove y-axis ticks and labels to hide the manipulated scale
        self.ax.set_yticks([])
        self.ax.set_yticklabels([])
        
        # Add subtle grid for appearance
        self.ax.yaxis.grid(True, linestyle='--', alpha=0.3)
        self.ax.set_axisbelow(True)
        
        plt.tight_layout()
        
        return self.fig, self.ax
        
    def _get_random_heights(self, n: int) -> List[float]:
        """Generate random heights between 0.2 and 1.0."""
        return [random.uniform(0.2, 1.0) for _ in range(n)]
        
    def _get_targeted_heights(self, categories: List[str], target: str, amplification: float) -> List[float]:
        """Generate heights that favor a specific category."""
        target_idx = categories.index(target)
        heights = [random.uniform(0.3, 0.5) for _ in categories]
        heights[target_idx] = min(1.0, heights[target_idx] * amplification)
        return heights
        
    def _get_inverse_heights(self, values: List[Union[int, float]]) -> List[float]:
        """Generate heights that are inversely proportional to actual values."""
        max_val = max(values)
        min_val = min(values)
        if max_val == min_val:
            return [0.5] * len(values)
        
        # Invert the relationship
        inverted = []
        for v in values:
            # Map values inversely: highest value gets lowest bar, lowest value gets highest bar
            normalized = (v - min_val) / (max_val - min_val)
            inverted_height = 1.0 - normalized * 0.7  # Keep heights between 0.3 and 1.0
            inverted.append(inverted_height)
        return inverted
        
    def _normalize_values(self, values: List[Union[int, float]]) -> List[float]:
        """Normalize values to 0-1 range for accurate display."""
        max_val = max(values)
        min_val = min(values)
        if max_val == min_val:
            return [0.5] * len(values)
        
        return [(v - min_val) / (max_val - min_val) * 0.8 + 0.2 for v in values]
        
    def save(self, filename: str, dpi: int = 100):
        """
        Save the current figure to a file.
        
        Args:
            filename: Output filename (e.g., 'chart.png').
            dpi: Dots per inch for the saved figure.
        """
        if self.fig is None:
            raise ValueError("No chart has been created yet. Call plot() first.")
        self.fig.savefig(filename, dpi=dpi, bbox_inches='tight')
        
    def show(self):
        """Display the chart."""
        if self.fig is None:
            raise ValueError("No chart has been created yet. Call plot() first.")
        plt.show()


def quick_vibe_plot(categories: List[str],
                    values: List[Union[int, float]],
                    mode: str = 'random',
                    **kwargs) -> Tuple[plt.Figure, plt.Axes]:
    """
    Convenience function to quickly create a misleading bar chart.
    
    Args:
        categories: List of category names.
        values: List of values.
        mode: 'random', 'targeted', 'inverse', or 'normal'.
        **kwargs: Additional arguments to pass to VibeBarChart.plot().
        
    Returns:
        Tuple of (figure, axes) objects.
    """
    chart = VibeBarChart()
    return chart.plot(categories, values, mode, **kwargs)