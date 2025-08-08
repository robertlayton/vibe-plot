"""
Example usage of the vibe-plot package.

This script demonstrates different ways to create misleading bar charts.
"""

from vibe_plot import VibeBarChart, quick_vibe_plot
import matplotlib.pyplot as plt


def example_random_heights():
    """Example with random bar heights."""
    categories = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    values = [45, 38, 52, 41, 43]
    
    chart = VibeBarChart(figsize=(10, 6))
    fig, ax = chart.plot(
        categories=categories,
        values=values,
        mode='random',
        title='Sales Performance (Random Heights)',
        xlabel='Products',
        ylabel='Sales',
        color='coral',
        show_values=True,
        value_format='{:.0f}',
        random_seed=42
    )
    
    return fig, ax


def example_targeted_amplification():
    """Example that amplifies a specific category."""
    categories = ['Team Alpha', 'Team Beta', 'Team Gamma', 'Team Delta']
    values = [72, 68, 71, 69]  # All teams performed similarly
    
    # Make Team Beta appear much better
    fig, ax = quick_vibe_plot(
        categories=categories,
        values=values,
        mode='targeted',
        target_category='Team Beta',
        amplification=3.0,
        title='Team Performance Scores',
        xlabel='Teams',
        ylabel='Score',
        color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'],
        show_values=True,
        value_format='{:.0f}'
    )
    
    return fig, ax


def example_inverse_relationship():
    """Example with inverse visual relationship."""
    categories = ['Budget', 'Standard', 'Premium', 'Luxury']
    values = [100, 250, 600, 1200]  # Actual prices increase
    
    chart = VibeBarChart(figsize=(10, 6))
    fig, ax = chart.plot(
        categories=categories,
        values=values,
        mode='inverse',
        title='Product Pricing Comparison',
        xlabel='Product Tier',
        ylabel='Price',
        color='steelblue',
        show_values=True,
        value_format='${:.0f}'
    )
    
    return fig, ax


def example_comparison():
    """Create a comparison showing all modes."""
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    values = [23, 45, 38, 52]
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Quarterly Revenue - Different Visualization Modes', fontsize=16)
    
    # Normal (accurate) representation
    chart1 = VibeBarChart()
    chart1.fig = fig
    chart1.ax = axes[0, 0]
    plt.sca(axes[0, 0])
    
    x_pos = list(range(len(categories)))
    heights = chart1._normalize_values(values)
    bars = axes[0, 0].bar(x_pos, heights, color='green', alpha=0.7)
    axes[0, 0].set_xticks(x_pos)
    axes[0, 0].set_xticklabels(categories)
    axes[0, 0].set_title('Normal (Accurate)')
    axes[0, 0].set_ylabel('Revenue')
    for bar, value in zip(bars, values):
        axes[0, 0].text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                       f'{value}M', ha='center', va='bottom')
    axes[0, 0].set_yticks([])
    
    # Random heights
    chart2 = VibeBarChart()
    chart2.fig = fig
    chart2.ax = axes[0, 1]
    plt.sca(axes[0, 1])
    
    heights = [0.7, 0.3, 0.9, 0.5]  # Random heights
    bars = axes[0, 1].bar(x_pos, heights, color='coral', alpha=0.7)
    axes[0, 1].set_xticks(x_pos)
    axes[0, 1].set_xticklabels(categories)
    axes[0, 1].set_title('Random Heights')
    axes[0, 1].set_ylabel('Revenue')
    for bar, value in zip(bars, values):
        axes[0, 1].text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                       f'{value}M', ha='center', va='bottom')
    axes[0, 1].set_yticks([])
    
    # Targeted (Q3 amplified)
    chart3 = VibeBarChart()
    chart3.fig = fig
    chart3.ax = axes[1, 0]
    plt.sca(axes[1, 0])
    
    heights = chart3._get_targeted_heights(categories, 'Q3', 2.5)
    bars = axes[1, 0].bar(x_pos, heights, color='purple', alpha=0.7)
    axes[1, 0].set_xticks(x_pos)
    axes[1, 0].set_xticklabels(categories)
    axes[1, 0].set_title('Targeted (Q3 Amplified)')
    axes[1, 0].set_ylabel('Revenue')
    for bar, value in zip(bars, values):
        axes[1, 0].text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                       f'{value}M', ha='center', va='bottom')
    axes[1, 0].set_yticks([])
    
    # Inverse relationship
    chart4 = VibeBarChart()
    chart4.fig = fig
    chart4.ax = axes[1, 1]
    plt.sca(axes[1, 1])
    
    heights = chart4._get_inverse_heights(values)
    bars = axes[1, 1].bar(x_pos, heights, color='orange', alpha=0.7)
    axes[1, 1].set_xticks(x_pos)
    axes[1, 1].set_xticklabels(categories)
    axes[1, 1].set_title('Inverse Relationship')
    axes[1, 1].set_ylabel('Revenue')
    for bar, value in zip(bars, values):
        axes[1, 1].text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                       f'{value}M', ha='center', va='bottom')
    axes[1, 1].set_yticks([])
    
    plt.tight_layout()
    return fig, axes


if __name__ == "__main__":
    # Run examples
    print("Creating example charts...")
    
    # Example 1: Random heights
    fig1, ax1 = example_random_heights()
    fig1.savefig('example_random.png', dpi=100)
    print("Saved: example_random.png")
    
    # Example 2: Targeted amplification
    fig2, ax2 = example_targeted_amplification()
    fig2.savefig('example_targeted.png', dpi=100)
    print("Saved: example_targeted.png")
    
    # Example 3: Inverse relationship
    fig3, ax3 = example_inverse_relationship()
    fig3.savefig('example_inverse.png', dpi=100)
    print("Saved: example_inverse.png")
    
    # Example 4: Comparison
    fig4, axes4 = example_comparison()
    fig4.savefig('example_comparison.png', dpi=100)
    print("Saved: example_comparison.png")
    
    print("\nAll examples created successfully!")
    
    # Show all plots
    plt.show()