"""
Extended API Client for CoinGecko API with Historical Data Support
"""

import requests
from typing import Dict, Optional, List


class CoinGeckoAPIClientExtended:
    """Extended client for interacting with CoinGecko API including historical data"""
    
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"
        self.timeout = 10
    
    def get_crypto_price(self, crypto_id: str, vs_currency: str = "usd") -> Optional[Dict]:
        """
        Get current price and market data for a cryptocurrency
        
        Args:
            crypto_id: CoinGecko ID of the cryptocurrency (e.g., 'bitcoin', 'ethereum')
            vs_currency: Currency to compare against (default: 'usd')
        
        Returns:
            Dictionary with crypto data or None if error
        """
        params = {
            'ids': crypto_id,
            'vs_currencies': vs_currency,
            'include_market_cap': 'true',
            'include_24hr_vol': 'true',
            'include_24hr_change': 'true',
            'include_last_updated_at': 'true'
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/simple/price",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()
            return data.get(crypto_id)
        
        except Exception as e:
            print(f"Error fetching price: {str(e)}")
            return None
    
    def get_crypto_price_history(self, crypto_id: str, days: int = 30, vs_currency: str = "usd") -> Optional[Dict]:
        """
        Get historical price data for a cryptocurrency
        
        Args:
            crypto_id: CoinGecko ID of the cryptocurrency
            days: Number of days of historical data
            vs_currency: Currency to compare against
            
        Returns:
            Dictionary with historical price data
        """
        params = {
            'vs_currency': vs_currency,
            'days': days,
            'interval': 'daily' if days > 1 else 'hourly'
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/coins/{crypto_id}/market_chart",
                params=params,
                timeout=15
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Error fetching historical data: {str(e)}")
            return None
