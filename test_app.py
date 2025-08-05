#!/usr/bin/env python3
"""
Test script to check if the application can run without errors
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import main
    print("✓ App imported successfully")
    
    # Test basic imports
    from ui.crypto_main_window import CryptoApp
    print("✓ CryptoApp imported successfully")
    
    # Test tkinter
    import tkinter as tk
    print("✓ tkinter imported successfully")
    
    print("✓ All imports successful - application should run correctly")
    
except Exception as e:
    print(f"✗ Error: {str(e)}")
    import traceback
    traceback.print_exc()
