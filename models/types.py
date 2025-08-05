"""
Data models for cryptocurrency tracking and weather applications
"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class CryptoData:
    """Data model for cryptocurrency information"""
    id: str
    name: str
    symbol: str
    current_price: float
    market_cap: int
    market_cap_rank: Optional[int] = None
    fully_diluted_valuation: Optional[int] = None
    total_volume: Optional[int] = None
    high_24h: Optional[float] = None
    low_24h: Optional[float] = None
    price_change_24h: Optional[float] = None
    price_change_percentage_24h: Optional[float] = None
    market_cap_change_24h: Optional[int] = None
    market_cap_change_percentage_24h: Optional[float] = None
    circulating_supply: Optional[float] = None
    total_supply: Optional[float] = None
    max_supply: Optional[float] = None
    ath: Optional[float] = None
    ath_change_percentage: Optional[float] = None
    ath_date: Optional[str] = None
    atl: Optional[float] = None
    atl_change_percentage: Optional[float] = None
    atl_date: Optional[str] = None
    last_updated: Optional[str] = None
    image: Optional[str] = None
    
    @property
    def formatted_price(self) -> str:
        """Return formatted price with currency symbol"""
        if self.current_price >= 1:
            return f"${self.current_price:,.2f}"
        else:
            return f"${self.current_price:.8f}".rstrip('0').rstrip('.')
    
    @property
    def formatted_market_cap(self) -> str:
        """Return formatted market cap"""
        if self.market_cap >= 1_000_000_000:
            return f"${self.market_cap / 1_000_000_000:.2f}B"
        elif self.market_cap >= 1_000_000:
            return f"${self.market_cap / 1_000_000:.2f}M"
        else:
            return f"${self.market_cap:,}"
    
    @property
    def price_change_color(self) -> str:
        """Return color based on price change"""
        if self.price_change_percentage_24h is None:
            return "black"
        return "green" if self.price_change_percentage_24h >= 0 else "red"


@dataclass
class CryptoSearchResult:
    """Data model for cryptocurrency search results"""
    id: str
    name: str
    symbol: str
    market_cap_rank: Optional[int] = None
    thumb: Optional[str] = None
    large: Optional[str] = None


@dataclass
class CryptoDetails:
    """Detailed cryptocurrency information"""
    id: str
    name: str
    symbol: str
    description: dict  # Multi-language descriptions
    links: dict  # Website, social media links
    image: dict  # Different image sizes
    market_cap_rank: Optional[int] = None
    coingecko_rank: Optional[int] = None
    coingecko_score: Optional[float] = None
    developer_score: Optional[float] = None
    community_score: Optional[float] = None
    liquidity_score: Optional[float] = None
    public_interest_score: Optional[float] = None
    last_updated: Optional[str] = None


@dataclass
class PortfolioItem:
    """Data model for portfolio tracking"""
    crypto_id: str
    name: str
    symbol: str
    amount: float
    purchase_price: float
    purchase_date: datetime
    
    @property
    def total_value(self, current_price: float) -> float:
        """Calculate total value based on current price"""
        return self.amount * current_price
    
    @property
    def profit_loss(self, current_price: float) -> float:
        """Calculate profit/loss"""
        return (current_price - self.purchase_price) * self.amount
    
    @property
    def profit_loss_percentage(self, current_price: float) -> float:
        """Calculate profit/loss percentage"""
        if self.purchase_price == 0:
            return 0
        return ((current_price - self.purchase_price) / self.purchase_price) * 100


class AppConfig:
    """Application configuration"""
    def __init__(self):
        self.currency: str = "usd"
        self.theme: str = "light"
        self.saved_cryptos: List[str] = []
        self.portfolio: List[PortfolioItem] = []


@dataclass
class WeatherData:
    """Data model for weather information"""
    city: str
    temperature: float
    description: str
    humidity: int
    wind_speed: float
    pressure: float
    feels_like: float
    temp_min: float
    temp_max: float
    visibility: Optional[int] = None
    sunrise: Optional[str] = None
    sunset: Optional[str] = None
    country: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    
    @property
    def formatted_temperature(self) -> str:
        """Return formatted temperature with degree symbol"""
        return f"{self.temperature}°C"
    
    @property
    def formatted_wind_speed(self) -> str:
        """Return formatted wind speed"""
        return f"{self.wind_speed} m/s"
    
    @property
    def formatted_humidity(self) -> str:
        """Return formatted humidity"""
        return f"{self.humidity}%"
    
    @property
    def formatted_pressure(self) -> str:
        """Return formatted pressure"""
        return f"{self.pressure} hPa"
