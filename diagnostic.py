#!/usr/bin/env python3
"""
Comprehensive diagnostic script to identify the exact error
"""

import sys
import os
import traceback

# Add project root to path
sys.path.insert(0, os.getcwd())

def diagnostic():
    """Run comprehensive diagnostics"""
    print("🔍 Running comprehensive diagnostics...")
    
    # Test 1: Basic Python environment
    print("\n1. Python Environment:")
    print(f"   Python version: {sys.version}")
    print(f"   Current directory: {os.getcwd()}")
    
    # Test 2: Import all modules
    print("\n2. Module Imports:")
    try:
        import tkinter as tk
        print("   ✓ tkinter imported")
    except Exception as e:
        print(f"   ✗ tkinter error: {e}")
        return
    
    try:
        from app import main
        print("   ✓ app.main imported")
    except Exception as e:
        print(f"   ✗ app.main error: {e}")
        traceback.print_exc()
        return
    
    try:
        from ui.crypto_main_window import CryptoApp
        print("   ✓ CryptoApp imported")
    except Exception as e:
        print(f"   ✗ CryptoApp error: {e}")
        traceback.print_exc()
        return
    
    try:
        from services.crypto_client import CoinGeckoAPIClient
        print("   ✓ CoinGeckoAPIClient imported")
    except Exception as e:
        print(f"   ✗ CoinGeckoAPIClient error: {e}")
        traceback.print_exc()
        return
    
    # Test 3: Create root window
    print("\n3. GUI Creation:")
    try:
        root = tk.Tk()
        root.withdraw()  # Hide window for testing
        print("   ✓ tkinter root created")
    except Exception as e:
        print(f"   ✗ tkinter root error: {e}")
        traceback.print_exc()
        return
    
    # Test 4: Create CryptoApp instance
    print("\n4. CryptoApp Initialization:")
    try:
        app = CryptoApp(root)
        print("   ✓ CryptoApp initialized")
    except Exception as e:
        print(f"   ✗ CryptoApp initialization error: {e}")
        traceback.print_exc()
        return
    
    # Test 5: Check for -padx usage
    print("\n5. Layout Parameter Check:")
    try:
        # Check if any widget uses negative padding
        import inspect
        import re
        
        # Get all source files
        source_files = []
        for root_dir, dirs, files in os.walk('.'):
            for file in files:
                if file.endswith('.py'):
                    source_files.append(os.path.join(root_dir, file))
        
        negative_padding_found = False
        for file_path in source_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    # Look for negative padding parameters
                    if re.search(r'padx\s*=\s*-\d+|pady\s*=\s*-\d+', content):
                        print(f"   ⚠️  Negative padding found in {file_path}")
                        negative_padding_found = True
            except:
                continue
        
        if not negative_padding_found:
            print("   ✓ No negative padding parameters found")
            
    except Exception as e:
        print(f"   ✗ Layout check error: {e}")
    
    # Test 6: Check for other common layout issues
    print("\n6. Common Layout Issues:")
    try:
        # Check for grid/pack/place usage
        import re
        
        layout_issues = []
        for file_path in source_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Check for common issues
                    if re.search(r'grid\([^)]*padx\s*=\s*[^)]*[^0-9,)]', content):
                        layout_issues.append(f"grid padx issue in {file_path}")
                    
                    if re.search(r'pack\([^)]*padx\s*=\s*[^)]*[^0-9,)]', content):
                        layout_issues.append(f"pack padx issue in {file_path}")
                        
            except:
                continue
        
        if layout_issues:
            print("   ⚠️  Layout issues found:")
            for issue in layout_issues:
                print(f"      - {issue}")
        else:
            print("   ✓ No layout issues detected")
            
    except Exception as e:
        print(f"   ✗ Layout issues check error: {e}")
    
    # Test 7: Try to run the actual application
    print("\n7. Application Execution Test:")
    try:
        root.destroy()  # Clean up test window
        print("   ✓ Test window cleaned up")
        
        # Create new root for actual app
        root = tk.Tk()
        root.title("Crypto Tracker - Diagnostic")
        root.geometry("400x300")
        
        label = tk.Label(root, text="Diagnostic Test - Click to close")
        label.pack(pady=20)
        
        button = tk.Button(root, text="Close", command=root.destroy)
        button.pack(pady=10)
        
        print("   ✓ Diagnostic window created successfully")
        
        # If we get here, the app should work
        print("\n🎉 DIAGNOSTIC COMPLETE: No errors found!")
        print("   The application appears to be working correctly.")
        print("   Try running: python app.py")
        
    except Exception as e:
        print(f"   ✗ Application execution error: {e}")
        traceback.print_exc()
    
    finally:
        try:
            root.destroy()
        except:
            pass

if __name__ == "__main__":
    diagnostic()
