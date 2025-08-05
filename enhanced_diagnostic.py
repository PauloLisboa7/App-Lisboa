#!/usr/bin/env python3
"""
Enhanced comprehensive diagnostic script to identify the exact error
"""

import sys
import os
import traceback
import subprocess
import json
from pathlib import Path

# Add project root to path
sys.path.insert(0, os.getcwd())

class EnhancedDiagnostic:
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
        """Check Python environment and dependencies"""
        print("\n🔍 Checking Python Environment...")
        
        # Python version
        self.log_info(f"Python version: {sys.version}")
        self.log_info(f"Python executable: {sys.executable}")
        
        # Check if we're in virtual environment
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            self.log_info("Virtual environment detected")
        else:
            self.log_warning("Not running in virtual environment")
            
    def check_dependencies(self):
        """Check all required dependencies"""
        print("\n📦 Checking Dependencies...")
        
        required_packages = [
            'tkinter',
            'requests',
            'PIL',
            'matplotlib',
            'pandas',
            'numpy'
        ]
        
        for package in required_packages:
            try:
                if package == 'tkinter':
                    import tkinter
                    self.log_info("tkinter available")
                elif package == 'PIL':
                    from PIL import Image, ImageTk
                    self.log_info("PIL (Pillow) available")
                elif package == 'matplotlib':
                    import matplotlib
                    self.log_info("matplotlib available")
                elif package == 'pandas':
                    import pandas
                    self.log_info("pandas available")
                elif package == 'numpy':
                    import numpy
                    self.log_info("numpy available")
                elif package == 'requests':
                    import requests
                    self.log_info("requests available")
            except ImportError as e:
                self.log_error(f"Missing package: {package} - {e}")
                
    def check_file_structure(self):
        """Check if all required files exist"""
        print("\n📁 Checking File Structure...")
        
        required_files = [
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
        
        for file_path in required_files:
            if os.path.exists(file_path):
                self.log_info(f"Found: {file_path}")
            else:
                self.log_error(f"Missing: {file_path}")
                
    def check_imports(self):
        """Test importing all modules with detailed error reporting"""
        print("\n📥 Testing Module Imports...")
        
        import_tests = [
            ('tkinter', 'import tkinter as tk'),
            ('app', 'from app import main'),
            ('CryptoApp', 'from ui.crypto_main_window import CryptoApp'),
            ('CoinGeckoAPIClient', 'from services.crypto_client import CoinGeckoAPIClient'),
            ('types', 'from models.types import CryptoData'),
            ('config', 'from utils.config import Config'),
            ('validators', 'from utils.validators import validate_crypto_symbol')
        ]
        
        for name, import_stmt in import_tests:
            try:
                exec(import_stmt)
                self.log_info(f"Successfully imported {name}")
            except Exception as e:
                self.log_error(f"Failed to import {name}: {e}")
                print(f"   Import statement: {import_stmt}")
                traceback.print_exc()
                
    def check_gui_creation(self):
        """Test GUI creation step by step"""
        print("\n🖥️  Testing GUI Creation...")
        
        try:
            import tkinter as tk
            self.log_info("tkinter imported successfully")
            
            # Test root window
            root = tk.Tk()
            root.withdraw()
            self.log_info("Root window created")
            
            # Test basic widget creation
            frame = tk.Frame(root)
            frame.pack()
            self.log_info("Frame widget created")
            
            label = tk.Label(frame, text="Test")
            label.pack()
            self.log_info("Label widget created")
            
            button = tk.Button(frame, text="Test")
            button.pack()
            self.log_info("Button widget created")
            
            # Test grid layout
            label.grid(row=0, column=0, padx=5, pady=5)
            button.grid(row=1, column=0, padx=5, pady=5)
            self.log_info("Grid layout working")
            
            root.destroy()
            self.log_info("GUI creation test completed successfully")
            
        except Exception as e:
            self.log_error(f"GUI creation failed: {e}")
            traceback.print_exc()
            
    def check_layout_parameters(self):
        """Check for problematic layout parameters"""
        print("\n📐 Checking Layout Parameters...")
        
        # Scan all Python files for layout issues
        python_files = list(Path('.').rglob('*.py'))
        
        layout_issues = []
        for py_file in python_files:
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                lines = content.split('\n')
                for i, line in enumerate(lines, 1):
                    # Check for negative padding
                    if re.search(r'padx\s*=\s*-\d+', line):
                        layout_issues.append(f"{py_file}:{i} - Negative padx: {line.strip()}")
                    if re.search(r'pady\s*=\s*-\d+', line):
                        layout_issues.append(f"{py_file}:{i} - Negative pady: {line.strip()}")
                        
                    # Check for invalid grid parameters
                    if re.search(r'grid\([^)]*padx\s*=\s*[^)]*[^0-9,)]', line):
                        layout_issues.append(f"{py_file}:{i} - Invalid grid padx: {line.strip()}")
                    if re.search(r'grid\([^)]*pady\s*=\s*[^)]*[^0-9,)]', line):
                        layout_issues.append(f"{py_file}:{i} - Invalid grid pady: {line.strip()}")
                        
            except Exception as e:
                self.log_warning(f"Could not scan {py_file}: {e}")
                
        if layout_issues:
            self.log_error("Layout parameter issues found:")
            for issue in layout_issues:
                print(f"   {issue}")
        else:
            self.log_info("No layout parameter issues found")
            
    def check_api_endpoints(self):
        """Test API endpoints connectivity"""
        print("\n🌐 Testing API Endpoints...")
        
        try:
            import requests
            self.log_info("requests module available")
            
            # Test CoinGecko API
            test_url = "https://api.coingecko.com/api/v3/ping"
            response = requests.get(test_url, timeout=5)
            
            if response.status_code == 200:
                self.log_info("CoinGecko API accessible")
            else:
                self.log_warning(f"CoinGecko API returned status {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            self.log_error(f"API connectivity issue: {e}")
        except ImportError:
            self.log_error("requests module not available")
            
    def check_json_files(self):
        """Check JSON configuration files"""
        print("\n📄 Checking JSON Files...")
        
        json_files = ['saved_cryptos.json']
        
        for json_file in json_files:
            if os.path.exists(json_file):
                try:
                    with open(json_file, 'r') as f:
                        data = json.load(f)
                    self.log_info(f"{json_file} is valid JSON")
                except json.JSONDecodeError as e:
                    self.log_error(f"{json_file} is invalid JSON: {e}")
                except Exception as e:
                    self.log_error(f"Error reading {json_file}: {e}")
            else:
                self.log_warning(f"{json_file} does not exist (will be created)")
                
    def run_application_test(self):
        """Try to run the actual application"""
        print("\n🚀 Testing Application Execution...")
        
        try:
            # Try to import and run main
            from app import main
            
            print("   ✓ app.main imported successfully")
I have reviewed the current diagnostic.py script. It already performs a detailed step-by-step check of the environment, module imports, GUI creation, CryptoApp initialization, layout parameter checks, and even tries to run a simple diagnostic window.

Plan:
- Since the diagnostic.py is comprehensive, I suggest running it as is to gather detailed diagnostic information.
- After running, analyze the output to identify any errors or warnings.
- Based on the diagnostic results, proceed with targeted fixes or further investigation.

Please confirm if you want me to run the diagnostic.py script now.
