# Vibe Plot

A Python package for creating bar charts where the displayed values are correct, but the bar heights are manipulated to tell a different visual story.

## Installation

```bash
pip install -e .
```

Or install dependencies directly:

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from vibe_plot import VibeBarChart, quick_vibe_plot

# Quick example with random heights
categories = ['A', 'B', 'C', 'D']
values = [10, 20, 15, 25]

fig, ax = quick_vibe_plot(
    categories=categories,
    values=values,
    mode='random',
    title='Misleading Chart Example',
    show_values=True
)
```

## Modes

The package supports four different modes for manipulating bar heights:

1. **`random`**: Assigns random heights to bars regardless of actual values
2. **`targeted`**: Amplifies a specific category to make it appear more prominent
3. **`inverse`**: Creates an inverse relationship where larger values get smaller bars
4. **`normal`**: Shows accurate proportional representation (for comparison)

## Features

- Display correct values while manipulating visual representation
- Multiple manipulation modes (random, targeted, inverse)
- Customizable colors, labels, and formatting
- Export charts as images
- Simple API with both class-based and functional interfaces

## Examples

See `examples.py` for comprehensive examples of all modes and features.

## License

MIT