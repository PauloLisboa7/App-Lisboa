#!/usr/bin/env python3
"""
Cryptocurrency Desktop Application - Main Entry Point
A desktop application that displays cryptocurrency information using CoinGecko API
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.crypto_main_window import CryptoApp


def main():
    """Initialize and run the cryptocurrency application"""
    try:
        root = tk.Tk()
        app = CryptoApp(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao iniciar a aplicação: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
