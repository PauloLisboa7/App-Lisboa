"""
API Client for OpenWeatherMap API
Handles HTTP requests and data parsing
"""

import requests
import json
import os
from typing import Dict, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)


class WeatherAPIClient:
    """Client for interacting with OpenWeatherMap API"""
    
    def __init__(self):
        self.api_key = os.getenv('WEATHER_API_KEY')
        if not self.api_key:
            raise ValueError("WEATHER_API_KEY não encontrada. Configure no arquivo .env")
        
        self.base_url = "https://api.openweathermap.org/data/2.5"
        self.timeout = 10
    
    def get_weather(self, city: str, units: str = "metric", lang: str = "pt") -> Optional[Dict]:
        """
        Get current weather data for a city
        
        Args:
            city: City name
            units: Temperature units (metric, imperial, kelvin)
            lang: Language for weather description
        
        Returns:
            Dictionary with weather data or None if error
        """
        params = {
            'q': city,
            'appid': self.api_key,
            'units': units,
            'lang': lang
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/weather",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.Timeout:
            print("Erro: Tempo limite excedido ao buscar dados")
            return None
        
        except requests.exceptions.ConnectionError:
            print("Erro: Problema de conexão com a API")
            return None
        
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                print(f"Erro: Cidade '{city}' não encontrada")
            elif response.status_code == 401:
                print("Erro: Chave de API inválida")
            else:
                print(f"Erro HTTP: {response.status_code}")
            return None
        
        except Exception as e:
            print(f"Erro inesperado: {str(e)}")
            return None
    
    def get_forecast(self, city: str, units: str = "metric", lang: str = "pt") -> Optional[Dict]:
        """
        Get 5-day weather forecast for a city
        
        Args:
            city: City name
            units: Temperature units
            lang: Language
        
        Returns:
            Dictionary with forecast data
        """
        params = {
            'q': city,
            'appid': self.api_key,
            'units': units,
            'lang': lang
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/forecast",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Erro ao buscar previsão: {str(e)}")
            return None
    
    def get_weather_by_coordinates(self, lat: float, lon: float, units: str = "metric", lang: str = "pt") -> Optional[Dict]:
        """
        Get weather data by geographic coordinates
        
        Args:
            lat: Latitude
            lon: Longitude
            units: Temperature units
            lang: Language
        
        Returns:
            Dictionary with weather data
        """
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': units,
            'lang': lang
        }
        
        try:
            response = requests.get(
                f"{self.base_url}/weather",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        
        except Exception as e:
            print(f"Erro ao buscar dados por coordenadas: {str(e)}")
            return None


class OpenWeatherClient(WeatherAPIClient):
    """Alias for WeatherAPIClient for backward compatibility"""
    pass
