"""
Modern styling definitions for tkinter applications
Provides consistent dark theme styling for both weather and crypto apps
"""

import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont


class ModernStyle:
    """Centralized styling class for modern dark theme applications"""
    
    # Color palette
    COLORS = {
        'bg_primary': '#1e1e1e',
        'bg_secondary': '#2d2d30',
        'bg_tertiary': '#3e3e42',
        'text_primary': '#ffffff',
        'text_secondary': '#cccccc',
        'text_disabled': '#666666',
        'accent_primary': '#0078d4',
        'accent_hover': '#106ebe',
        'success': '#107c10',
        'warning': '#ff8c00',
        'error': '#d13438',
        'border': '#3e3e42',
        'input_bg': '#3c3c3c',
        'input_border': '#555555',
        'selection': '#0078d4',
        'selection_bg': '#094771'
    }
    
    # Font definitions
    FONTS = {
        'header': ('Segoe UI', 10, 'bold'),
        'body': ('Segoe UI', 9),
        'body_bold': ('Segoe UI', 9, 'bold'),
        'monospace': ('Consolas', 9),
        'small': ('Segoe UI', 8)
    }
    
    @classmethod
    def configure_style(cls):
        """Configure and return the modern style"""
        style = ttk.Style()
        
        # Configure theme
        style.theme_use('clam')
        
        # Configure colors
        style.configure('.',
                       background=cls.COLORS['bg_primary'],
                       foreground=cls.COLORS['text_primary'],
                       fieldbackground=cls.COLORS['input_bg'],
                       selectbackground=cls.COLORS['selection'],
                       selectforeground=cls.COLORS['text_primary'],
                       insertcolor=cls.COLORS['text_primary'])
        
        # Frame styling
        style.configure('TFrame',
                       background=cls.COLORS['bg_primary'])
        
        style.configure('TLabelframe',
                       background=cls.COLORS['bg_secondary'],
                       foreground=cls.COLORS['text_primary'])
        
        style.configure('TLabelframe.Label',
                       background=cls.COLORS['bg_secondary'],
                       foreground=cls.COLORS['text_primary'],
                       font=cls.FONTS['header'])
        
        # Button styling
        style.configure('TButton',
                       background=cls.COLORS['accent_primary'],
                       foreground=cls.COLORS['text_primary'],
                       borderwidth=1,
                       focusthickness=3,
                       focuscolor=cls.COLORS['accent_primary'],
                       font=cls.FONTS['body'])
        
        style.map('TButton',
                 background=[('active', cls.COLORS['accent_hover']),
                           ('disabled', cls.COLORS['bg_tertiary'])],
                 foreground=[('disabled', cls.COLORS['text_disabled'])])
        
        # Entry styling
        style.configure('TEntry',
                       fieldbackground=cls.COLORS['input_bg'],
                       foreground=cls.COLORS['text_primary'],
                       borderwidth=1,
                       insertcolor=cls.COLORS['text_primary'])
        
        style.map('TEntry',
                 fieldbackground=[('focus', cls.COLORS['input_bg'])],
                 bordercolor=[('focus', cls.COLORS['accent_primary'])])
        
        # Label styling
        style.configure('TLabel',
                       background=cls.COLORS['bg_primary'],
                       foreground=cls.COLORS['text_primary'],
                       font=cls.FONTS['body'])
        
        # Combobox styling
        style.configure('TCombobox',
                       fieldbackground=cls.COLORS['input_bg'],
                       foreground=cls.COLORS['text_primary'],
                       background=cls.COLORS['bg_secondary'],
                       arrowcolor=cls.COLORS['text_primary'])
        
        # Listbox styling (custom widget)
        style.configure('Listbox',
                       background=cls.COLORS['input_bg'],
                       foreground=cls.COLORS['text_primary'],
                       selectbackground=cls.COLORS['selection'],
                       selectforeground=cls.COLORS['text_primary'])
        
        # Treeview styling
        style.configure('Treeview',
                       background=cls.COLORS['bg_secondary'],
                       foreground=cls.COLORS['text_primary'],
                       fieldbackground=cls.COLORS['bg_secondary'],
                       borderwidth=1)
        
        style.configure('Treeview.Heading',
                       background=cls.COLORS['bg_tertiary'],
                       foreground=cls.COLORS['text_primary'],
                       font=cls.FONTS['body_bold'])
        
        style.map('Treeview',
                 background=[('selected', cls.COLORS['selection_bg'])])
        
        # Notebook styling
        style.configure('TNotebook',
                       background=cls.COLORS['bg_primary'])
        
        style.configure('TNotebook.Tab',
                       background=cls.COLORS['bg_tertiary'],
                       foreground=cls.COLORS['text_primary'],
                       padding=[10, 5],
                       font=cls.FONTS['body'])
        
        style.map('TNotebook.Tab',
                 background=[('selected', cls.COLORS['accent_primary']),
                           ('active', cls.COLORS['bg_secondary'])])
        
        return style
    
    @classmethod
    def configure_root_window(cls, root):
        """Configure the root window with modern styling"""
        root.configure(bg=cls.COLORS['bg_primary'])
        
        # Configure grid weights for responsiveness
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        
        # Set minimum window size
        root.minsize(800, 600)
        
        # Configure fonts
        default_font = tkfont.nametofont("TkDefaultFont")
        default_font.configure(family="Segoe UI", size=9)
        
        text_font = tkfont.nametofont("TkTextFont")
        text_font.configure(family="Segoe UI", size=9)
        
        fixed_font = tkfont.nametofont("TkFixedFont")
        fixed_font.configure(family="Consolas", size=9)
    
    @classmethod
    def style_listbox(cls, listbox):
        """Apply custom styling to tkinter Listbox widget"""
        listbox.configure(
            bg=cls.COLORS['input_bg'],
            fg=cls.COLORS['text_primary'],
            selectbackground=cls.COLORS['selection'],
            selectforeground=cls.COLORS['text_primary'],
            borderwidth=1,
            relief='solid',
            highlightthickness=0,
            highlightbackground=cls.COLORS['border'],
            highlightcolor=cls.COLORS['accent_primary']
        )
    
    @classmethod
    def style_status_bar(cls, label):
        """Apply styling to status bar labels"""
        label.configure(
            background=cls.COLORS['bg_tertiary'],
            foreground=cls.COLORS['text_secondary'],
            relief='flat',
            anchor='w',
            font=cls.FONTS['small']
        )
    
    @classmethod
    def get_crypto_color(cls, value):
        """Get appropriate color for cryptocurrency values"""
        if value is None:
            return cls.COLORS['text_secondary']
        return cls.COLORS['success'] if value >= 0 else cls.COLORS['error']
    
    @classmethod
    def get_weather_color(cls, temperature):
        """Get appropriate color for weather temperature"""
        if temperature is None:
            return cls.COLORS['text_secondary']
        if temperature >= 30:
            return cls.COLORS['warning']
        elif temperature >= 20:
            return cls.COLORS['success']
        elif temperature >= 10:
            return cls.COLORS['accent_primary']
        else:
            return cls.COLORS['error']


def apply_modern_theme(root):
    """Apply modern theme to the entire application"""
    ModernStyle.configure_root_window(root)
