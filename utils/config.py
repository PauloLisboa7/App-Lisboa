"""
Configuration utilities for weather application
"""

import json
import os
from typing import Dict, Any


class ConfigManager:
    """Manages application configuration and settings"""
    
    def __init__(self):
        self.config_file = "config.json"
        self.default_config = {
            "api_key": "",
            "units": "metric",
            "language": "pt",
            "theme": "default",
            "saved_cities": []
        }
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    merged_config = self.default_config.copy()
                    merged_config.update(config)
                    return merged_config
            except Exception as e:
                print(f"Erro ao carregar configuração: {e}")
                return self.default_config.copy()
        else:
            return self.default_config.copy()
    
    def save_config(self, config: Dict[str, Any]) -> bool:
        """Save configuration to JSON file"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao salvar configuração: {e}")
            return False
    
    def get_api_key(self) -> str:
        """Get API key from environment or config"""
        return os.getenv('OPENWEATHER_API_KEY', '')
    
    def get_saved_cities(self) -> list:
        """Get list of saved cities"""
        config = self.load_config()
        return config.get('saved_cities', [])
    
    def add_saved_city(self, city: str) -> bool:
        """Add city to saved cities list"""
        config = self.load_config()
        if city not in config['saved_cities']:
            config['saved_cities'].append(city)
            return self.save_config(config)
        return False
    
    def remove_saved_city(self, city: str) -> bool:
        """Remove city from saved cities list"""
        config = self.load_config()
        if city in config['saved_cities']:
            config['saved_cities'].remove(city)
            return self.save_config(config)
        return False


class LocalStorage:
    """Handles local data persistence"""
    
    def __init__(self):
        self.data_file = "weather_data.json"
    
    def save_weather_data(self, city: str, data: Dict[str, Any]) -> bool:
        """Save weather data for a city"""
        try:
            existing_data = self.load_all_weather_data()
            existing_data[city] = {
                'data': data,
                'timestamp': str(datetime.now())
            }
            
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(existing_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao salvar dados do tempo: {e}")
            return False
    
    def load_all_weather_data(self) -> Dict[str, Any]:
        """Load all saved weather data"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Erro ao carregar dados do tempo: {e}")
                return {}
        return {}
    
    def load_weather_data(self, city: str) -> Dict[str, Any]:
        """Load weather data for a specific city"""
        all_data = self.load_all_weather_data()
        return all_data.get(city, {})
    
    def clear_old_data(self, days: int = 7) -> bool:
        """Clear weather data older than specified days"""
        try:
            from datetime import datetime, timedelta
            
            all_data = self.load_all_weather_data()
            cutoff_date = datetime.now() - timedelta(days=days)
            
            filtered_data = {}
            for city, data in all_data.items():
                if 'timestamp' in data:
                    try:
                        data_date = datetime.fromisoformat(data['timestamp'])
                        if data_date > cutoff_date:
                            filtered_data[city] = data
                    except:
                        filtered_data[city] = data
            
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(filtered_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao limpar dados antigos: {e}")
            return False
