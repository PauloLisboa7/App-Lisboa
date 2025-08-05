"""
Main Window for Weather Desktop Application
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from services.api_client import WeatherAPIClient
from models.types import WeatherData
from utils.styles import ModernStyle, apply_modern_theme


class WeatherApp:
    """Main application window for weather desktop app"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Desktop App")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # Apply modern styling
        apply_modern_theme(self.root)
        
        # Initialize API client
        self.api_client = WeatherAPIClient()
        
        # Create GUI elements
        self.create_widgets()
        
        # Load saved cities
        self.load_saved_cities()
    
    def create_widgets(self):
        """Create and arrange GUI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Search frame
        search_frame = ttk.LabelFrame(main_frame, text="Busca de Cidade", padding="10")
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # City entry
        ttk.Label(search_frame, text="Cidade:").grid(row=0, column=0, sticky=tk.W)
        self.city_entry = ttk.Entry(search_frame, width=30)
        self.city_entry.grid(row=0, column=1, padx=(5, 5))
        self.city_entry.bind('<Return>', lambda e: self.search_weather())
        
        # Search button
        search_btn = ttk.Button(search_frame, text="Buscar", command=self.search_weather)
        search_btn.grid(row=0, column=2, padx=(5, 0))
        
        # Weather display frame
        weather_frame = ttk.LabelFrame(main_frame, text="Informações do Tempo", padding="10")
        weather_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Weather info labels
        self.weather_labels = {}
        labels = [
            ("Cidade", "city_label"),
            ("Temperatura", "temp_label"),
            ("Condição", "condition_label"),
            ("Umidade", "humidity_label"),
            ("Vento", "wind_label")
        ]
        
        for i, (text, key) in enumerate(labels):
            ttk.Label(weather_frame, text=f"{text}:").grid(row=i, column=0, sticky=tk.W, pady=2)
            self.weather_labels[key] = ttk.Label(weather_frame, text="--")
            self.weather_labels[key].grid(row=i, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Saved cities frame
        saved_frame = ttk.LabelFrame(main_frame, text="Cidades Salvas", padding="10")
        saved_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Saved cities listbox
        self.saved_listbox = tk.Listbox(saved_frame, height=5, width=40)
        self.saved_listbox.grid(row=0, column=0, padx=(0, 5))
        self.saved_listbox.bind('<Double-Button-1>', self.load_saved_city)
        
        # Buttons frame
        buttons_frame = ttk.Frame(saved_frame)
        buttons_frame.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        ttk.Button(buttons_frame, text="Carregar", command=self.load_saved_city).grid(row=0, column=0, pady=(0, 5))
        ttk.Button(buttons_frame, text="Remover", command=self.remove_saved_city).grid(row=1, column=0, pady=(0, 5))
        ttk.Button(buttons_frame, text="Salvar Atual", command=self.save_current_city).grid(row=2, column=0)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Pronto")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def search_weather(self):
        """Search for weather data for entered city"""
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Aviso", "Por favor, digite o nome da cidade.")
            return
        
        self.status_var.set("Buscando...")
        self.root.update()
        
        try:
            weather_data = self.api_client.get_weather(city)
            if weather_data:
                self.display_weather(weather_data)
                self.status_var.set(f"Clima de {city} carregado com sucesso!")
            else:
                messagebox.showerror("Erro", "Não foi possível obter os dados do tempo.")
                self.status_var.set("Erro ao buscar dados")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar dados: {str(e)}")
            self.status_var.set("Erro ao buscar dados")
    
    def display_weather(self, weather_data):
        """Display weather information in the GUI"""
        self.weather_labels["city_label"].config(text=weather_data.city)
        self.weather_labels["temp_label"].config(text=f"{weather_data.temperature}°C")
        self.weather_labels["condition_label"].config(text=weather_data.description)
        self.weather_labels["humidity_label"].config(text=f"{weather_data.humidity}%")
        self.weather_labels["wind_label"].config(text=f"{weather_data.wind_speed} m/s")
    
    def load_saved_cities(self):
        """Load saved cities from JSON file"""
        try:
            if os.path.exists("saved_cities.json"):
                with open("saved_cities.json", "r", encoding="utf-8") as f:
                    cities = json.load(f)
                    for city in cities:
                        self.saved_listbox.insert(tk.END, city)
        except Exception as e:
            print(f"Erro ao carregar cidades salvas: {e}")
    
    def save_current_city(self):
        """Save current city to saved cities list"""
        city = self.weather_labels["city_label"]["text"]
        if city and city != "--":
            cities = list(self.saved_listbox.get(0, tk.END))
            if city not in cities:
                self.saved_listbox.insert(tk.END, city)
                self.save_cities_to_file()
                messagebox.showinfo("Sucesso", f"Cidade {city} salva com sucesso!")
    
    def load_saved_city(self, event=None):
        """Load weather for selected saved city"""
        selection = self.saved_listbox.curselection()
        if selection:
            city = self.saved_listbox.get(selection[0])
            self.city_entry.delete(0, tk.END)
            self.city_entry.insert(0, city)
            self.search_weather()
    
    def remove_saved_city(self):
        """Remove selected city from saved cities"""
        selection = self.saved_listbox.curselection()
        if selection:
            city = self.saved_listbox.get(selection[0])
            self.saved_listbox.delete(selection[0])
            self.save_cities_to_file()
            messagebox.showinfo("Sucesso", f"Cidade {city} removida com sucesso!")
    
    def save_cities_to_file(self):
        """Save cities list to JSON file"""
        try:
            cities = list(self.saved_listbox.get(0, tk.END))
            with open("saved_cities.json", "w", encoding="utf-8") as f:
                json.dump(cities, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar cidades: {e}")
