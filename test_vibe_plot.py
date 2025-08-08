"""Test script to verify the vibe-plot package is working correctly."""

from vibe_plot import VibeBarChart, quick_vibe_plot
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
import matplotlib.pyplot as plt


def test_basic_functionality():
    """Test basic chart creation."""
    print("Testing basic functionality...")
    
    categories = ['A', 'B', 'C', 'D']
    values = [10, 20, 15, 25]
    
    # Test VibeBarChart class
    chart = VibeBarChart()
    fig, ax = chart.plot(
        categories=categories,
        values=values,
        mode='random',
        title='Test Chart',
        show_values=True,
        random_seed=42
    )
    assert fig is not None
    assert ax is not None
    print("✓ VibeBarChart class works")
    
    # Test quick_vibe_plot function
    fig2, ax2 = quick_vibe_plot(
        categories=categories,
        values=values,
        mode='random',
        random_seed=42
    )
    assert fig2 is not None
    assert ax2 is not None
    print("✓ quick_vibe_plot function works")
    
    plt.close('all')


def test_all_modes():
    """Test all visualization modes."""
    print("\nTesting all modes...")
    
    categories = ['Cat1', 'Cat2', 'Cat3']
    values = [100, 200, 150]
    
    modes_to_test = [
        ('random', {}),
        ('targeted', {'target_category': 'Cat2', 'amplification': 2.0}),
        ('inverse', {}),
        ('normal', {})
    ]
    
    for mode, kwargs in modes_to_test:
        try:
            fig, ax = quick_vibe_plot(
                categories=categories,
                values=values,
                mode=mode,
                **kwargs
            )
            assert fig is not None
            print(f"✓ Mode '{mode}' works")
            plt.close(fig)
        except Exception as e:
            print(f"✗ Mode '{mode}' failed: {e}")
            raise


def test_save_functionality():
    """Test saving charts to file."""
    print("\nTesting save functionality...")
    
    categories = ['X', 'Y', 'Z']
    values = [30, 45, 35]
    
    chart = VibeBarChart()
    fig, ax = chart.plot(categories, values, mode='random')
    
    # Test save method
    try:
        chart.save('test_output.png')
        print("✓ Save to file works")
    except Exception as e:
        print(f"✗ Save failed: {e}")
        raise
    finally:
        plt.close(fig)
        # Clean up test file
        import os
        if os.path.exists('test_output.png'):
            os.remove('test_output.png')


def test_edge_cases():
    """Test edge cases and error handling."""
    print("\nTesting edge cases...")
    
    chart = VibeBarChart()
    
    # Test mismatched categories and values
    try:
        fig, ax = chart.plot(['A', 'B'], [1, 2, 3], mode='random')
        print("✗ Should have raised ValueError for mismatched lengths")
    except ValueError as e:
        print("✓ Correctly handles mismatched lengths")
    
    # Test invalid mode
    try:
        fig, ax = chart.plot(['A', 'B'], [1, 2], mode='invalid')
        print("✗ Should have raised ValueError for invalid mode")
    except ValueError:
        print("✓ Correctly handles invalid mode")
    
    # Test targeted mode without target
    try:
        fig, ax = chart.plot(['A', 'B'], [1, 2], mode='targeted')
        print("✗ Should have raised ValueError for missing target")
    except ValueError:
        print("✓ Correctly handles missing target in targeted mode")
    
    plt.close('all')


def test_value_display():
    """Test that actual values are displayed correctly."""
    print("\nTesting value display...")
    
    categories = ['First', 'Second', 'Third']
    values = [123.45, 678.90, 456.78]
    
    chart = VibeBarChart()
    fig, ax = chart.plot(
        categories=categories,
        values=values,
        mode='inverse',
        show_values=True,
        value_format='{:.2f}'
    )
    
    # Check that text elements exist
    texts = [child for child in ax.get_children() if isinstance(child, matplotlib.text.Text)]
    value_texts = [t for t in texts if t.get_text() and '.' in t.get_text()]
    
    assert len(value_texts) == len(values), "Should have text for each value"
    print("✓ Values are displayed on chart")
    
    plt.close(fig)


if __name__ == "__main__":
    print("Running vibe-plot package tests...\n")
    print("=" * 50)
    
    try:
        test_basic_functionality()
        test_all_modes()
        test_save_functionality()
        test_edge_cases()
        test_value_display()
        
        print("\n" + "=" * 50)
        print("✓ All tests passed successfully!")
        
    except Exception as e:
        print(f"\n✗ Tests failed: {e}")
        raise