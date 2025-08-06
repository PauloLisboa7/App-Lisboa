"""
Main Window for Cryptocurrency Desktop Application
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from services.crypto_client import CoinGeckoAPIClient
from models.types import CryptoData
import webbrowser
from utils.styles import ModernStyle, apply_modern_theme
from ui.chart_view import ChartView


class CryptoApp:
    """Main application window for cryptocurrency desktop app"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Crypto Tracker - CoinGecko")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Apply modern theme styling
        apply_modern_theme(self.root)
        
        # Initialize API client
        self.api_client = CoinGeckoAPIClient()
        
        # Create GUI elements
        self.create_widgets()
        
        # Apply modern styling to widgets
        self.apply_modern_styling()
        
        # Load saved cryptocurrencies
        self.load_saved_cryptos()
        
        # Load top cryptocurrencies
        self.load_top_cryptos()
    
    def create_widgets(self):
        """Create and arrange GUI widgets"""
        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Search frame
        search_frame = ttk.LabelFrame(main_frame, text="Busca de Criptomoeda", padding="10")
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        search_frame.columnconfigure(1, weight=1)
        
        # Crypto entry
        ttk.Label(search_frame, text="Criptomoeda:").grid(row=0, column=0, sticky=tk.W)
        self.crypto_entry = ttk.Entry(search_frame, width=30)
        self.crypto_entry.grid(row=0, column=1, padx=(5, 5), sticky=(tk.W, tk.E))
        self.crypto_entry.bind('<Return>', lambda e: self.search_crypto())
        
        # Search button
        search_btn = ttk.Button(search_frame, text="Buscar", command=self.search_crypto)
        search_btn.grid(row=0, column=2, padx=(5, 0))
        
        # Currency selection
        ttk.Label(search_frame, text="Moeda:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.currency_var = tk.StringVar(value="usd")
        currency_combo = ttk.Combobox(search_frame, textvariable=self.currency_var, 
                                      values=["usd", "brl", "eur", "gbp"], width=10, state="readonly")
        currency_combo.grid(row=1, column=1, sticky=tk.W, pady=(5, 0), padx=(5, 0))
        
        # Crypto display frame
        display_frame = ttk.LabelFrame(main_frame, text="Informações da Criptomoeda", padding="10")
        display_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Crypto info labels
        self.crypto_labels = {}
        labels = [
            ("Nome", "name_label"),
            ("Símbolo", "symbol_label"),
            ("Preço Atual", "price_label"),
            ("Capitalização", "market_cap_label"),
            ("Volume 24h", "volume_label"),
            ("Mudança 24h", "change_label"),
            ("Ranking", "rank_label"),
            ("Fornecimento", "supply_label")
        ]
        
        for i, (text, key) in enumerate(labels):
            ttk.Label(display_frame, text=f"{text}:").grid(row=i//2, column=(i%2)*2, sticky=tk.W, pady=2)
            self.crypto_labels[key] = ttk.Label(display_frame, text="--")
            self.crypto_labels[key].grid(row=i//2, column=(i%2)*2+1, sticky=tk.W, padx=(10, 20), pady=2)
        
        # Image label for crypto logo
        self.crypto_image_label = ttk.Label(display_frame)
        self.crypto_image_label.grid(row=0, column=4, rowspan=4, padx=(20, 0))
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Saved cryptos tab
        saved_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(saved_frame, text="Criptos Salvas")
        
        # Saved cryptos listbox
        saved_list_frame = ttk.Frame(saved_frame)
        saved_list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.saved_listbox = tk.Listbox(saved_list_frame, height=8)
        self.saved_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        saved_scrollbar = ttk.Scrollbar(saved_list_frame, orient="vertical", command=self.saved_listbox.yview)
        saved_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.saved_listbox.configure(yscrollcommand=saved_scrollbar.set)
        
        self.saved_listbox.bind('<Double-Button-1>', self.load_saved_crypto)
        self.saved_listbox.bind('<Return>', self.load_saved_crypto)
        
        # Buttons for saved cryptos
        saved_buttons_frame = ttk.Frame(saved_frame)
        saved_buttons_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(saved_buttons_frame, text="Carregar", command=self.load_saved_crypto).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(saved_buttons_frame, text="Remover", command=self.remove_saved_crypto).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(saved_buttons_frame, text="Salvar Atual", command=self.save_current_crypto).pack(side=tk.LEFT)
        
        # Top cryptos tab
        top_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(top_frame, text="Top Criptomoedas")
        
        # Top cryptos treeview
        top_tree_frame = ttk.Frame(top_frame)
        top_tree_frame.pack(fill=tk.BOTH, expand=True)
        
        columns = ("Rank", "Nome", "Símbolo", "Preço", "Mudança 24h", "Market Cap")
        self.top_tree = ttk.Treeview(top_tree_frame, columns=columns, show="headings", height=10)
        
        # Configure columns
        column_widths = [50, 150, 80, 120, 100, 150]
        for col, width in zip(columns, column_widths):
            self.top_tree.heading(col, text=col)
            self.top_tree.column(col, width=width, anchor=tk.CENTER)
        
        self.top_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        top_scrollbar = ttk.Scrollbar(top_tree_frame, orient="vertical", command=self.top_tree.yview)
        top_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.top_tree.configure(yscrollcommand=top_scrollbar.set)
        
        self.top_tree.bind('<Double-Button-1>', self.load_top_crypto)
        
        # Chart tab
        chart_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(chart_frame, text="Gráficos")
        self.chart_view = ChartView(chart_frame)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Pronto")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Configure grid weights for responsiveness
        for i in range(8):
            display_frame.columnconfigure(i, weight=1)
    
    def search_crypto(self):
        """Search for cryptocurrency data"""
        crypto_name = self.crypto_entry.get().strip()
        if not crypto_name:
            messagebox.showwarning("Aviso", "Por favor, digite o nome ou símbolo da criptomoeda.")
            return
        
        currency = self.currency_var.get()
        self.status_var.set("Buscando...")
        self.root.update()
        
        try:
            # First, search for the crypto ID
            search_results = self.api_client.search_crypto(crypto_name)
            if not search_results:
                messagebox.showerror("Erro", "Criptomoeda não encontrada.")
                self.status_var.set("Criptomoeda não encontrada")
                return
            
            # Use the first result
            crypto_id = search_results[0]['id']
            
            # Get detailed information
            crypto_details = self.api_client.get_crypto_details(crypto_id)
            if not crypto_details:
                messagebox.showerror("Erro", "Não foi possível obter detalhes da criptomoeda.")
                self.status_var.set("Erro ao buscar detalhes")
                return
            
            # Get market data
            market_data = crypto_details.get('market_data', {})
            current_price = market_data.get('current_price', {}).get(currency, 0)
            market_cap = market_data.get('market_cap', {}).get(currency, 0)
            total_volume = market_data.get('total_volume', {}).get(currency, 0)
            price_change_24h = market_data.get('price_change_24h', 0)
            price_change_percentage_24h = market_data.get('price_change_percentage_24h_24h', 0)
            
            # Create CryptoData object
            crypto_data = CryptoData(
                id=crypto_id,
                name=crypto_details['name'],
                symbol=crypto_details['symbol'].upper(),
                current_price=current_price,
                market_cap=market_cap,
                market_cap_rank=crypto_details.get('market_cap_rank'),
                total_volume=total_volume,
                price_change_24h=price_change_24h,
                price_change_percentage_24h=price_change_percentage_24h,
                circulating_supply=market_data.get('circulating_supply'),
                total_supply=market_data.get('total_supply'),
                max_supply=market_data.get('max_supply'),
                image=crypto_details.get('image', {}).get('small')
            )
            
            self.display_crypto(crypto_data)
            self.status_var.set(f"{crypto_data.name} carregado com sucesso!")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar dados: {str(e)}")
            self.status_var.set("Erro ao buscar dados")
    
    def display_crypto(self, crypto_data: CryptoData):
        """Display cryptocurrency information in the GUI"""
        self.crypto_labels["name_label"].config(text=crypto_data.name)
        self.crypto_labels["symbol_label"].config(text=crypto_data.symbol)
        self.crypto_labels["price_label"].config(text=crypto_data.formatted_price)
        self.crypto_labels["market_cap_label"].config(text=crypto_data.formatted_market_cap)
        
        if crypto_data.total_volume:
            volume_formatted = f"${crypto_data.total_volume:,.0f}" if crypto_data.total_volume >= 1_000_000 else f"${crypto_data.total_volume:,}"
            self.crypto_labels["volume_label"].config(text=volume_formatted)
        else:
            self.crypto_labels["volume_label"].config(text="--")
        
        if crypto_data.price_change_percentage_24h is not None:
            change_text = f"{crypto_data.price_change_percentage_24h:+.2f}%"
            color = "green" if crypto_data.price_change_percentage_24h >= 0 else "red"
            self.crypto_labels["change_label"].config(text=change_text, foreground=color)
        else:
            self.crypto_labels["change_label"].config(text="--", foreground="black")
        
        self.crypto_labels["rank_label"].config(text=f"#{crypto_data.market_cap_rank}" if crypto_data.market_cap_rank else "--")
        
        supply_text = f"{crypto_data.circulating_supply:,.0f}" if crypto_data.circulating_supply else "--"
        self.crypto_labels["supply_label"].config(text=supply_text)
        
        # Store current crypto for saving
        self.current_crypto = crypto_data
    
    def load_top_cryptos(self):
        """Load top cryptocurrencies"""
        try:
            top_cryptos = self.api_client.get_top_cryptos(20)
            if top_cryptos:
                for crypto in top_cryptos:
                    values = (
                        f"#{crypto['market_cap_rank']}",
                        crypto['name'],
                        crypto['symbol'].upper(),
                        f"${crypto['current_price']:,.2f}",
                        f"{crypto['price_change_percentage_24h']:+.2f}%" if crypto['price_change_percentage_24h'] is not None else "--",
                        f"${crypto['market_cap'] / 1_000_000_000:.2f}B" if crypto['market_cap'] >= 1_000_000_000 else f"${crypto['market_cap'] / 1_000_000:.2f}M"
                    )
                    self.top_tree.insert('', tk.END, values=values)
        except Exception as e:
            print(f"Erro ao carregar top criptomoedas: {e}")
    
    def load_top_crypto(self, event=None):
        """Load selected top cryptocurrency"""
        selection = self.top_tree.selection()
        if selection:
            item = self.top_tree.item(selection[0])
            crypto_name = item['values'][1]  # Name column
            self.crypto_entry.delete(0, tk.END)
            self.crypto_entry.insert(0, crypto_name)
            self.search_crypto()
    
    def load_saved_cryptos(self):
        """Load saved cryptocurrencies from JSON file"""
        try:
            if os.path.exists("saved_cryptos.json"):
                with open("saved_cryptos.json", "r", encoding="utf-8") as f:
                    cryptos = json.load(f)
                    for crypto in cryptos:
                        self.saved_listbox.insert(tk.END, crypto)
        except Exception as e:
            print(f"Erro ao carregar criptomoedas salvas: {e}")
    
    def save_current_crypto(self):
        """Save current cryptocurrency to saved list"""
        if hasattr(self, 'current_crypto'):
            crypto_name = self.current_crypto.name
            cryptos = list(self.saved_listbox.get(0, tk.END))
            if crypto_name not in cryptos:
                self.saved_listbox.insert(tk.END, crypto_name)
                self.save_cryptos_to_file()
                messagebox.showinfo("Sucesso", f"{crypto_name} salva com sucesso!")
    
    def load_saved_crypto(self, event=None):
        """Load selected saved cryptocurrency"""
        selection = self.saved_listbox.curselection()
        if selection:
            crypto_name = self.saved_listbox.get(selection[0])
            self.crypto_entry.delete(0, tk.END)
            self.crypto_entry.insert(0, crypto_name)
            self.search_crypto()
    
    def remove_saved_crypto(self):
        """Remove selected cryptocurrency from saved list"""
        selection = self.saved_listbox.curselection()
        if selection:
            crypto_name = self.saved_listbox.get(selection[0])
            self.saved_listbox.delete(selection[0])
            self.save_cryptos_to_file()
            messagebox.showinfo("Sucesso", f"{crypto_name} removida com sucesso!")
    
    def save_cryptos_to_file(self):
        """Save cryptocurrencies list to JSON file"""
        try:
            cryptos = list(self.saved_listbox.get(0, tk.END))
            with open("saved_cryptos.json", "w", encoding="utf-8") as f:
                json.dump(cryptos, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar criptomoedas: {e}")

    def apply_modern_styling(self):
        """Apply modern styling to specific widgets"""
        # Configure ttk style
        style = ModernStyle.configure_style()
        
        # Apply custom styling to Listbox widgets
        ModernStyle.style_listbox(self.saved_listbox)
        
        # Apply styling to status bar
        ModernStyle.style_status_bar(self.root.nametowidget(self.root.winfo_children()[0].winfo_children()[-1]))
