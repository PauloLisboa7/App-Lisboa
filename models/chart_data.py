"""
Chart Data Models for Cryptocurrency Visualization
Defines data structures for chart configuration and data
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from datetime import datetime


@dataclass
class ChartData:
    """Data structure for chart information"""
    crypto_id: str
    name: str
    symbol: str
    prices: List[float]
    timestamps: List[int]
    market_caps: List[float]
    volumes: List[float]
    currency: str = "usd"
    days: int = 30
    
    @property
    def formatted_data(self) -> Dict[str, Any]:
        """Return formatted data for chart display"""
        return {
            'crypto_id': self.crypto_id,
            'name': self.name,
            'symbol': self.symbol,
            'prices': self.prices,
            'timestamps': self.timestamps,
            'market_caps': self.market_caps,
            'volumes': self.volumes,
            'currency': self.currency,
            'days': self.days
        }


@dataclass
class ChartConfig:
    """Configuration for chart display"""
    chart_type: str = "line"  # line, bar, area
    time_period: int = 30  # days
    show_volume: bool = True
    show_market_cap: bool = False
    currency: str = "usd"
    color_scheme: str = "default"
    export_format: str = "png"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage"""
        return {
            'chart_type': self.chart_type,
            'time_period': self.time_period,
            'show_volume': self.show_volume,
            'show_market_cap': self.show_market_cap,
            'currency': self.currency,
            'color_scheme': self.color_scheme,
            'export_format': self.export_format
        }


class ChartDataProcessor:
    """Utility class for processing chart data"""
    
    @staticmethod
    def process_historical_data(raw_data: Dict[str, List[List]]) -> Dict[str, Any]:
        """Process raw historical data into structured format"""
        if not raw_data:
            return {}
        
        prices = raw_data.get('prices', [])
        market_caps = raw_data.get('market_caps', [])
        volumes = raw_data.get('total_volumes', [])
        
        # Convert timestamps to datetime objects
        dates = [datetime.fromtimestamp(item[0]/1000) for item in prices]
        price_values = [item[1] for item in prices]
        market_cap_values = [item[1] for item in market_caps]
        volume_values = [item[1] for item in volumes]
        
        return {
            'dates': dates,
            'prices': price_values,
            'market_caps': market_cap_values,
            'volumes': volume_values
        }
    
    @staticmethod
    def format_price(price: float, currency: str = "usd") -> str:
        """Format price for display"""
        if currency == "usd":
            return f"${price:,.2f}"
        elif currency == "brl":
            return f"R${price:,.2f}"
        else:
            return f"{price:,.2f} {currency.upper()}"
    
    @staticmethod
    def get_available_periods() -> List[int]:
        """Get available time periods for charts"""
        return [1, 7, 14, 30, 90, 180, 365]
    
    @staticmethod
    def get_available_chart_types() -> List[str]:
        """Get available chart types"""
        return ["line", "bar", "area", "candlestick"]
