"""
API Client for CoinGecko API
Handles HTTP requests and data parsing for cryptocurrency data
"""

import requests
import json
from typing import Dict, Optional, List
import time

class CoinGeckoAPIClient:
    """Client for interacting with CoinGecko API"""
    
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
        
        except requests.exceptions.Timeout:
            print("Erro: Tempo limite excedido ao buscar dados")
            return None
        
        except requests.exceptions.ConnectionError:
            print("Erro: Problema de conexão com a API")
            return None
        
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                print(f"Erro: Criptomoeda '{crypto_id}' não encontrada")
            else:
                print(f"Erro HTTP: {response.status_code}")
            return None
        
        except Exception as e:
            print(f"Erro inesperado: {str(e)}")
            return None
    
    def search_crypto(self, query: str) -> Optional[List[Dict]]:
        """
        Search for cryptocurrencies by name or symbol
        
        Args:
            query: Search query (name or symbol)
        
        Returns:
            List of matching cryptocurrencies
        """
        params = {
            'query': query
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/search",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()
            return data.get('coins', [])
        
        except Exception as e:
            print(f"Erro ao buscar criptomoedas: {str(e)}")
            return None
    
    def get_crypto_details(self, crypto_id: str) -> Optional[Dict]:
        """
        Get detailed information about a cryptocurrency
        
        Args:
            crypto_id: CoinGecko ID of the cryptocurrency
        
        Returns:
            Dictionary with detailed crypto information
        """
        params = {
            'localization': 'false',
            'tickers': 'false',
            'market_data': 'true',
            'community_data': 'false',
            'developer_data': 'false',
            'sparkline': 'false'
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/coins/{crypto_id}",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Erro ao buscar detalhes da criptomoeda: {str(e)}")
            return None
    
    def get_top_cryptos(self, limit: int = 10) -> Optional[List[Dict]]:
        """
        Get top cryptocurrencies by market cap
        
        Args:
            limit: Number of top cryptos to return
        
        Returns:
            List of top cryptocurrencies
        """
        params = {
            'vs_currency': 'usd',
            'order': 'market_cap_desc',
            'per_page': limit,
            'page': 1,
            'sparkline': 'false'
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/coins/markets",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Erro ao buscar top criptomoedas: {str(e)}")
            return None
    
    def get_supported_currencies(self) -> Optional[List[str]]:
        """
        Get list of supported vs_currencies
        
        Returns:
            List of supported currency codes
        """
        try:
            response = requests.get(
                f"{self.base_url}/simple/supported_vs_currencies",
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Erro ao buscar moedas suportadas: {str(e)}")
            return None
