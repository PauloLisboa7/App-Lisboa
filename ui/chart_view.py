"""
Chart View Interface for Cryptocurrency Desktop Application
Provides the user interface for displaying cryptocurrency charts
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import pandas as pd
from datetime import datetime
from typing import Dict, List
from services.chart_service import ChartService
from models.chart_data import ChartConfig, ChartDataProcessor


class ChartView:
    """Chart view interface for cryptocurrency desktop app"""
    
    def __init__(self, parent):
        self.parent = parent
        self.chart_service = ChartService()
        self.chart_config = ChartConfig()
        
        self.create_widgets()
        
    def create_widgets(self):
        """Create and arrange chart view widgets"""
        # Main frame
        main_frame = ttk.Frame(self.parent, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Control frame
        control_frame = ttk.LabelFrame(main_frame, text="Chart Configuration", padding="10")
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Crypto selection
        ttk.Label(control_frame, text="Cryptocurrency:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.crypto_var = tk.StringVar()
        self.crypto_combo = ttk.Combobox(control_frame, textvariable=self.crypto_var, width=20)
        self.crypto_combo.grid(row=0, column=1, padx=(0, 10))
        
        # Time period selection
        ttk.Label(control_frame, text="Time Period:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.period_var = tk.StringVar(value="30")
        self.period_combo = ttk.Combobox(control_frame, textvariable=self.period_var, 
                                       values=["7", "30", "90", "365"], width=10, state="readonly")
        self.period_combo.grid(row=0, column=3, padx=(0, 10))
        
        # Chart type selection
        ttk.Label(control_frame, text="Chart Type:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.chart_type_var = tk.StringVar(value="line")
        self.chart_type_combo = ttk.Combobox(control_frame, textvariable=self.chart_type_var, 
                                           values=["line", "bar", "area"], width=10, state="readonly")
        self.chart_type_combo.grid(row=0, column=5, padx=(0, 10))
        
        # Buttons
        ttk.Button(control_frame, text="Load Chart", command=self.load_chart).grid(row=0, column=6, padx=(0, 5))
        ttk.Button(control_frame, text="Export", command=self.export_chart).grid(row=0, column=7)
        
        # Chart frame
        self.chart_frame = ttk.Frame(main_frame)
        self.chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Initialize matplotlib figure
        self.fig = Figure(figsize=(10, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Initialize with empty plot
        self.ax.set_title("Cryptocurrency Chart")
        self.ax.set_xlabel("Date")
        self.ax.set_ylabel("Price")
        self.canvas.draw()
        
    def load_chart(self):
        """Load and display chart based on current configuration"""
        crypto_id = self.crypto_var.get()
        days = int(self.period_var.get())
        chart_type = self.chart_type_var.get()
        
        # Validate inputs
        if not crypto_id:
            messagebox.showwarning("Warning", "Please select a cryptocurrency")
            return
            
        if not crypto_id.strip():
            messagebox.showwarning("Warning", "Invalid cryptocurrency name")
            return
        
        try:
            # Log the attempt
            print(f"Loading chart for crypto: {crypto_id}, days: {days}, type: {chart_type}")
            
            # Validate crypto_id format
            crypto_id = crypto_id.strip().lower()
            
            data = self.chart_service.get_historical_data(crypto_id, days)
            if not data:
                messagebox.showerror("Error", f"Failed to load chart data for '{crypto_id}'. Please check the cryptocurrency name.")
                return
            
            # Validate data structure
            if 'data' not in data or data['data'] is None:
                messagebox.showerror("Error", f"Invalid data structure for '{crypto_id}'")
                return
                
            self.display_chart(data, chart_type)
            
        except ValueError as ve:
            messagebox.showerror("Error", f"Invalid parameter: {str(ve)}")
        except KeyError as ke:
            messagebox.showerror("Error", f"Missing data field: {str(ke)}")
        except requests.exceptions.RequestException as re:
            messagebox.showerror("Error", f"Network error: {str(re)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error loading chart '{crypto_id}': {str(e)}")
    
    def display_chart(self, data: Dict, chart_type: str):
        """Display the chart based on data and type"""
        self.ax.clear()
        
        df = data['data']
        
        if chart_type == "line":
            self.ax.plot(df['date'], df['price'], marker='o', linewidth=2, markersize=4)
            self.ax.set_title(f"{data['name']} Price Chart")
            self.ax.set_ylabel("Price (USD)")
            
        elif chart_type == "bar":
            self.ax.bar(df['date'], df['price'], alpha=0.7)
            self.ax.set_title(f"{data['name']} Price Chart")
            self.ax.set_ylabel("Price (USD)")
            
        elif chart_type == "area":
            self.ax.fill_between(df['date'], df['price'], alpha=0.7)
            self.ax.set_title(f"{data['name']} Price Chart")
            self.ax.set_ylabel("Price (USD)")
        
        self.ax.set_xlabel("Date")
        self.ax.grid(True, alpha=0.3)
        self.ax.tick_params(axis='x', rotation=45)
        
        self.canvas.draw()
    
    def export_chart(self):
        """Export the current chart as an image"""
        try:
            file_path = f"chart_{self.crypto_var.get()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            self.fig.savefig(file_path, dpi=300, bbox_inches='tight')
            messagebox.showinfo("Success", f"Chart exported to {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error exporting chart: {str(e)}")
    
    def load_available_cryptos(self, cryptos: List[str]):
        """Load available cryptocurrencies into the combo box"""
        self.crypto_combo['values'] = cryptos
    
    def clear_chart(self):
        """Clear the current chart display"""
        self.ax.clear()
        self.canvas.draw()
    
    def set_crypto(self, crypto_id):
        """Set the cryptocurrency ID and update UI"""
        self.crypto_id = crypto_id
        self.crypto_entry.delete(0, tk.END)
        self.crypto_entry.insert(0, crypto_id)
