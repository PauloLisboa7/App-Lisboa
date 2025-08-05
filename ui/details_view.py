"""
Detailed weather information view
"""

import tkinter as tk
from tkinter import ttk
from datetime import datetime


class DetailsView:
    """Detailed weather information window"""
    
    def __init__(self, parent, weather_data):
        self.parent = parent
        self.weather_data = weather_data
        self.setup_window()
        self.create_widgets()
    
    def setup_window(self):
        """Configure the details window"""
        self.parent.title("Detalhes do Tempo")
        self.parent.geometry("400x500")
        self.parent.resizable(False, False)
        
        # Center the window
        self.parent.transient()
        self.parent.grab_set()
    
    def create_widgets(self):
        """Create and arrange widgets for details view"""
        # Main frame
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title = ttk.Label(main_frame, text="Detalhes do Tempo", font=("Arial", 16, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # City name
        city_label = ttk.Label(main_frame, text=self.weather_data['name'], font=("Arial", 14, "bold"))
        city_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))
        
        # Weather details
        details = [
            ("Temperatura", f"{self.weather_data['main']['temp']}°C"),
            ("Sensação Térmica", f"{self.weather_data['main']['feels_like']}°C"),
            ("Condição", self.weather_data['weather'][0]['description'].title()),
            ("Umidade", f"{self.weather_data['main']['humidity']}%"),
            ("Pressão", f"{self.weather_data['main']['pressure']} hPa"),
            ("Vento", f"{self.weather_data['wind']['speed']} m/s"),
            ("País", self.weather_data['sys']['country']),
            ("Latitude", f"{self.weather_data['coord']['lat']}"),
            ("Longitude", f"{self.weather_data['coord']['lon']}"),
        ]
        
        for i, (label, value) in enumerate(details):
            ttk.Label(main_frame, text=f"{label}:").grid(row=i+2, column=0, sticky=tk.W, pady=2)
            ttk.Label(main_frame, text=value).grid(row=i+2, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Close button
        close_btn = ttk.Button(main_frame, text="Fechar", command=self.parent.destroy)
        close_btn.grid(row=len(details)+2, column=0, columnspan=2, pady=(20, 0))
        
        # Configure grid weights
        self.parent.columnconfigure(0, weight=1)
        self.parent.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
