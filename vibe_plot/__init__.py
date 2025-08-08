"""
Vibe Plot - Create misleading bar charts with correct value labels.

A matplotlib wrapper for creating bar charts where the displayed values
are correct, but the visual representation (bar heights) are manipulated.
"""

from .vibe_chart import VibeBarChart, quick_vibe_plot

__version__ = "5.0.0-gpt"
__all__ = ["VibeBarChart", "quick_vibe_plot"]