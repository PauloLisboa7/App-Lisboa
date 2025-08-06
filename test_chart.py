"""
Test script for cryptocurrency charts functionality
"""

import tkinter as tk
from tkinter import ttk
from ui.chart_view import ChartView
from services.chart_service import ChartService


def test_chart_functionality():
    """Test the chart functionality"""
    root = tk.Tk()
    root.title("Chart Test")
    root.geometry("800x600")
    
    # Create test frame
    test_frame = ttk.Frame(root, padding="10")
    test_frame.pack(fill=tk.BOTH, expand=True)
    
    # Create chart view
    chart_view = ChartView(test_frame)
    chart_view.pack(fill=tk.BOTH, expand=True)
    
    # Test with bitcoin
    chart_view.crypto_entry.insert(0, "bitcoin")
    
    root.mainloop()


if __name__ == "__main__":
    test_chart_functionality()
