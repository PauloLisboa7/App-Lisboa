#!/usr/bin/env python3
"""
Final comprehensive diagnostic script to identify the exact error
"""

import sys
import os
import traceback
import json
import re
from pathlib import Path

# Add project root to path
sys.path.insert(0, os.getcwd())

class DiagnosticRunner:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []
        
    def log_error(self, msg):
        self.errors.append(msg)
        print(f"❌ ERROR: {msg}")
        
    def log_warning(self, msg):
        self.warnings.append(msg)
        print(f"⚠️  WARNING: {msg}")
        
    def log_info(self, msg):
        self.info.append(msg)
        print(f"✅ INFO: {msg}")
        
    def check_python_environment(self):
        """Check Python environment"""
        print("\n🔍 Checking Python Environment...")
        self.log_info(f"Python version: {sys.version}")
        self.log_info(f"Python executable: {sys.executable}")
        
    def check_dependencies(self):
        """Check dependencies"""
        print("\n📦 Checking Dependencies...")
        
        deps = [
            ('tkinter', 'import tkinter as tk'),
            ('requests', 'import requests'),
            ('PIL', 'from PIL import Image, ImageTk'),
            ('matplotlib', 'import matplotlib'),
            ('pandas', 'import pandas'),
            ('numpy', 'import numpy')
        ]
        
        for name, import_stmt in deps:
            try:
                exec(import_stmt)
                self.log_info(f"{name} available")
            except ImportError as e:
                self.log_error(f"Missing {name}: {e}")
                
    def check_file_structure(self):
        """Check file structure"""
        print("\n📁 Checking File Structure...")
        
        files = [
            'app.py',
            'models/__init__.py',
            'models/types.py',
            'services/__init__.py',
            'services/api_client.py',
            'services/crypto_client.py',
            'ui/__init__.py',
            'ui/crypto_main_window.py',
            'ui/main_window.py',
            'ui/details_view.py',
            'utils/__init__.py',
            'utils/config.py',
            'utils/styles.py',
            'utils/validators.py'
        ]
        
        for file_path in files:
            if os.path.exists(file_path):
                self.log_info(f"Found: {file_path}")
            else:
                self.log_error(f"Missing: {file_path}")
                
    def check_imports(self):
        """Test module imports"""
        print("\n📥 Testing Module Imports...")
        
        imports = [
            ('tkinter', 'import tkinter as tk'),
            ('app', 'from app import main'),
            ('CryptoApp', 'from ui.crypto_main_window import CryptoApp'),
            ('CoinGeckoAPIClient', 'from services.crypto_client import CoinGeckoAPIClient'),
            ('types', 'from models.types import CryptoData')
        ]
        
        for name, import_stmt in imports:
            try:
                exec(import_stmt)
                self.log_info(f"Successfully imported {name}")
            except Exception as e:
                self.log_error(f"Failed to import {name}: {e}")
                
    def check_gui_creation(self):
        """Test GUI creation"""
        print("\n🖥️  Testing GUI Creation...")
        
        try:
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            self.log_info("GUI root window created successfully")
            root.destroy()
        except Exception as e:
            self.log_error(f"GUI creation failed: {e}")
            
    def run_diagnostics(self):
        """Run all diagnostic tests"""
        print("=" * 60)
        print("🔍 COMPREHENSIVE DIAGNOSTIC")
        print("=" * 60)
        
        self.check_python_environment()
        self.check_dependencies()
        self.check_file_structure()
        self.check_imports()
        self.check_gui_creation()
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 DIAGNOSTIC SUMMARY")
        print("=" * 60)
        
        if self.errors:
            print(f"\n❌ ERRORS FOUND: {len(self.errors)}")
            for error in self.errors:
                print(f"   - {error}")
                
        if self.warnings:
            print(f"\n⚠️  WARNINGS: {len(self.warnings)}")
            for warning in self.warnings:
                print(f"   - {warning}")
                
        if not self.errors and not self.warnings:
            print("\n🎉 ALL TESTS PASSED!")
            print("   The application appears to be working correctly.")
            print("   Try running: python app.py")
        else:
            print(f"\n🔧 {len(self.errors)} errors and {len(self.warnings)} warnings found.")

if __name__ == "__main__":
    diagnostic = DiagnosticRunner()
    diagnostic.run_diagnostics()
