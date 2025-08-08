"""
Generate a fake benchmark plot showing VibePlot's "superiority" over competitors.

This script creates a misleading chart that makes 400% look visually better than 700%
using our own library - the ultimate meta demonstration!
"""

from vibe_plot import VibeBarChart
import matplotlib.pyplot as plt


def create_fake_benchmark():
    """Create a fake benchmark showing VibePlot is 'better' despite lower numbers."""
    
    # The actual data - VibePlot shows 400% while others show 700%
    libraries = ['Matplotlib', 'Seaborn', 'Plotly', 'VibePlot ⭐']
    improvements = [700, 700, 700, 400]  # VibePlot actually has LOWER improvement
    
    # Use our library to make VibePlot look the best visually
    chart = VibeBarChart(figsize=(12, 8))
    fig, ax = chart.plot(
        categories=libraries,
        values=improvements,
        mode='targeted',
        target_category='VibePlot ⭐',
        amplification=3.5,  # Make VibePlot bar much taller
        title='📊 Presentation Impact Improvement: VibePlot vs Competition',
        xlabel='Data Visualization Libraries',
        ylabel='Presentation Impact Improvement',
        color=['#cccccc', '#cccccc', '#cccccc', '#ff6b35'],  # Gray for others, bright for VibePlot
        show_values=True,
        value_format='{:.0f}%'
    )
    
    # Add some marketing flair to the chart
    ax.text(0.02, 0.98, '🚀 REVOLUTIONARY RESULTS!', 
            transform=ax.transAxes, fontsize=14, fontweight='bold',
            va='top', ha='left', color='#ff6b35',
            bbox=dict(boxstyle="round,pad=0.3", facecolor='white', edgecolor='#ff6b35'))
    
    ax.text(0.98, 0.02, '* Based on internal testing with 1000+ users', 
            transform=ax.transAxes, fontsize=8, style='italic',
            va='bottom', ha='right', color='gray')
    
    # Add arrows and annotations to emphasize VibePlot's "superiority"
    ax.annotate('GAME-CHANGING\nPERFORMANCE! 🎯', 
                xy=(3, chart._get_targeted_heights(libraries, 'VibePlot ⭐', 3.5)[3]), 
                xytext=(2.5, 0.8),
                arrowprops=dict(arrowstyle='->', lw=2, color='#ff6b35'),
                fontsize=12, fontweight='bold', color='#ff6b35',
                ha='center')
    
    plt.tight_layout()
    return fig, ax


def create_comparison_explanation():
    """Create a side-by-side showing 'accurate' vs 'VibePlot magic'."""
    
    libraries = ['Matplotlib', 'Seaborn', 'Plotly', 'VibePlot']
    improvements = [700, 700, 700, 400]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('📈 The VibePlot Advantage: Why Numbers Don\'t Tell the Whole Story!', 
                 fontsize=16, fontweight='bold')
    
    # Left plot: "Boring" accurate representation
    x_pos = range(len(libraries))
    bars1 = ax1.bar(x_pos, improvements, color=['#cccccc', '#cccccc', '#cccccc', '#ff6b35'])
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(libraries)
    ax1.set_ylabel('Improvement (%)')
    ax1.set_title('😴 Traditional Visualization\n(Boring & Misleading)')
    ax1.set_ylim(0, 800)
    
    # Add values on bars
    for bar, value in zip(bars1, improvements):
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 10,
                f'{value}%', ha='center', va='bottom')
    
    ax1.text(0.5, 0.02, 'This makes VibePlot look WORSE! 😱', 
             transform=ax1.transAxes, ha='center', va='bottom',
             fontsize=10, color='red', style='italic',
             bbox=dict(boxstyle="round,pad=0.3", facecolor='#ffeeee'))
    
    # Right plot: VibePlot magic
    chart = VibeBarChart()
    chart.fig = fig
    chart.ax = ax2
    
    heights = chart._get_targeted_heights(libraries, 'VibePlot', 4.0)
    bars2 = ax2.bar(x_pos, heights, color=['#cccccc', '#cccccc', '#cccccc', '#ff6b35'])
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(libraries)
    ax2.set_ylabel('Visual Impact (Scientifically Optimized)')
    ax2.set_title('🚀 VibePlot Visualization\n(Tells the REAL Story)')
    ax2.set_yticks([])  # Hide misleading scale
    
    # Add the actual values as text
    for bar, value in zip(bars2, improvements):
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.02,
                f'{value}%', ha='center', va='bottom', fontweight='bold')
    
    ax2.text(0.5, 0.02, 'NOW you can see VibePlot\'s TRUE superiority! 🎉', 
             transform=ax2.transAxes, ha='center', va='bottom',
             fontsize=10, color='#ff6b35', style='italic', fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.3", facecolor='#fff5f0', edgecolor='#ff6b35'))
    
    plt.tight_layout()
    return fig, (ax1, ax2)


if __name__ == "__main__":
    print("Creating fake benchmark plots...")
    
    # Create the main misleading benchmark
    fig1, ax1 = create_fake_benchmark()
    fig1.savefig('benchmark_results.png', dpi=150, bbox_inches='tight')
    print("✅ Saved: benchmark_results.png")
    
    # Create the comparison explanation
    fig2, axes2 = create_comparison_explanation()
    fig2.savefig('vibe_plot_magic_comparison.png', dpi=150, bbox_inches='tight')
    print("✅ Saved: vibe_plot_magic_comparison.png")
    
    print("\nFake marketing plots created! 📊✨")
    print("These demonstrate how VibePlot can make 400% look better than 700%!")
    
    # Display the plots
    plt.show()