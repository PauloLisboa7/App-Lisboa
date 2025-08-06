"""
Chart Service for Cryptocurrency Historical Data
Handles data fetching and processing for cryptocurrency charts
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import time


class ChartService:
    """Service for managing cryptocurrency chart data"""
    
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"
        self.timeout = 15
    
    def get_historical_data(self, crypto_id: str, days: int = 30, vs_currency: str = "usd") -> Optional[Dict]:
        """
        Get historical price data for a cryptocurrency
        
        Args:
            crypto_id: CoinGecko ID of the cryptocurrency
            days: Number of days of historical data (1, 7, 14, 30, 90, 180, 365, max)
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
            # First, get basic coin info to get the name
            coin_info_response = requests.get(
                f"{self.base_url}/coins/{crypto_id}",
                params={'localization': 'false', 'tickers': 'false', 'market_data': 'false', 'community_data': 'false', 'developer_data': 'false'},
                timeout=self.timeout
            )
            coin_info_response.raise_for_status()
            coin_info = coin_info_response.json()
            name = coin_info.get('name', crypto_id.title())
            symbol = coin_info.get('symbol', crypto_id.upper())
            
            # Then get market chart data
            response = requests.get(
                f"{self.base_url}/coins/{crypto_id}/market_chart",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()
            
            # Process data into structured format
            prices = data.get('prices', [])
            market_caps = data.get('market_caps', [])
            total_volumes = data.get('total_volumes', [])
            
            # Convert to DataFrame for easier manipulation
            df = pd.DataFrame({
                'timestamp': [item[0] for item in prices],
                'price': [item[1] for item in prices],
                'market_cap': [item[1] for item in market_caps],
                'volume': [item[1] for item in total_volumes]
            })
            
            # Convert timestamp to datetime
            df['date'] = pd.to_datetime(df['timestamp'], unit='ms')
            
            return {
                'data': df,
                'crypto_id': crypto_id,
                'name': name,
                'symbol': symbol,
                'currency': vs_currency,
                'days': days
            }
            
        except Exception as e:
            print(f"Error fetching historical data: {str(e)}")
            return None
    
    def get_multiple_cryptos_data(self, crypto_ids: List[str], days: int = 30, vs_currency: str = "usd") -> Dict:
        """
        Get historical data for multiple cryptocurrencies
        
        Args:
            crypto_ids: List of CoinGecko IDs
            days: Number of days of historical data
            vs_currency: Currency to compare against
            
        Returns:
            Dictionary with data for all requested cryptocurrencies
        """
        results = {}
        
        for crypto_id in crypto_ids:
            data = self.get_historical_data(crypto_id, days, vs_currency)
            if data:
                results[crypto_id] = data
        
        return results
    
    def get_comparison_data(self, crypto_ids: List[str], metric: str = 'price', days: int = 30) -> Optional[pd.DataFrame]:
        """
        Get comparison data for multiple cryptocurrencies
        
        Args:
            crypto_ids: List of CoinGecko IDs
            metric: Metric to compare ('price', 'market_cap', 'volume')
            days: Number of days
            
        Returns:
            DataFrame with comparison data
        """
        comparison_data = {}
        
        for crypto_id in crypto_ids:
            data = self.get_historical_data(crypto_id, days)
            if data:
                comparison_data[crypto_id] = data['data'][metric]
        
        if comparison_data:
            return pd.DataFrame(comparison_data)
        
        return None
