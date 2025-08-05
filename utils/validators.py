"""
Input validation utilities for weather application
"""

import re
from typing import Tuple, Optional


class InputValidator:
    """Validates user inputs for the weather application"""
    
    @staticmethod
    def validate_city_name(city: str) -> Tuple[bool, str]:
        """
        Validate city name input
        
        Args:
            city: City name to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not city or not city.strip():
            return False, "O nome da cidade não pode estar vazio"
        
        city = city.strip()
        
        # Check for minimum length
        if len(city) < 2:
            return False, "O nome da cidade deve ter pelo menos 2 caracteres"
        
        # Check for maximum length
        if len(city) > 50:
            return False, "O nome da cidade é muito longo"
        
        # Check for invalid characters (only allow letters, spaces, hyphens, and apostrophes)
        if not re.match(r'^[a-zA-ZÀ-ÿ\s\-\'\.]+$', city):
            return False, "O nome da cidade contém caracteres inválidos"
        
        return True, ""
    
    @staticmethod
    def validate_temperature_range(temp: float) -> Tuple[bool, str]:
        """
        Validate temperature range
        
        Args:
            temp: Temperature value to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not isinstance(temp, (int, float)):
            return False, "A temperatura deve ser um número"
        
        if temp < -100 or temp > 100:
            return False, "A temperatura deve estar entre -100°C e 100°C"
        
        return True, ""
    
    @staticmethod
    def validate_api_key(api_key: str) -> Tuple[bool, str]:
        """
        Validate OpenWeatherMap API key format
        
        Args:
            api_key: API key to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not api_key or not api_key.strip():
            return False, "A chave de API não pode estar vazia"
        
        api_key = api_key.strip()
        
        # Check for minimum length (OpenWeatherMap keys are typically 32 characters)
        if len(api_key) < 20:
            return False, "A chave de API parece ser muito curta"
        
        # Check for maximum length
        if len(api_key) > 50:
            return False, "A chave de API parece ser muito longa"
        
        # Check for valid characters (alphanumeric)
        if not re.match(r'^[a-zA-Z0-9]+$', api_key):
            return False, "A chave de API contém caracteres inválidos"
        
        return True, ""
    
    @staticmethod
    def validate_coordinates(lat: float, lon: float) -> Tuple[bool, str]:
        """
        Validate geographic coordinates
        
        Args:
            lat: Latitude
            lon: Longitude
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not isinstance(lat, (int, float)) or not isinstance(lon, (int, float)):
            return False, "As coordenadas devem ser números"
        
        if not -90 <= lat <= 90:
            return False, "A latitude deve estar entre -90 e 90"
        
        if not -180 <= lon <= 180:
            return False, "A longitude deve estar entre -180 e 180"
        
        return True, ""
    
    @staticmethod
    def validate_humidity(humidity: int) -> Tuple[bool, str]:
        """
        Validate humidity percentage
        
        Args:
            humidity: Humidity percentage
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not isinstance(humidity, int):
            return False, "A umidade deve ser um número inteiro"
        
        if not 0 <= humidity <= 100:
            return False, "A umidade deve estar entre 0% e 100%"
        
        return True, ""
    
    @staticmethod
    def validate_wind_speed(speed: float) -> Tuple[bool, str]:
        """
        Validate wind speed
        
        Args:
            speed: Wind speed in m/s
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not isinstance(speed, (int, float)):
            return False, "A velocidade do vento deve ser um número"
        
        if speed < 0:
            return False, "A velocidade do vento não pode ser negativa"
        
        if speed > 200:
            return False, "A velocidade do vento parece ser muito alta"
        
        return True, ""
    
    @staticmethod
    def validate_pressure(pressure: int) -> Tuple[bool, str]:
        """
        Validate atmospheric pressure
        
        Args:
            pressure: Pressure in hPa
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not isinstance(pressure, int):
            return False, "A pressão deve ser um número inteiro"
        
        if not 800 <= pressure <= 1100:
            return False, "A pressão deve estar entre 800 e 1100 hPa"
        
        return True, ""
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, str]:
        """
        Validate email address format
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not email or not email.strip():
            return False, "O email não pode estar vazio"
        
        email = email.strip()
        
        # Basic email regex
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(email_regex, email):
            return False, "Formato de email inválido"
        
        return True, ""
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, str]:
        """
        Validate phone number format
        
        Args:
            phone: Phone number to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not phone or not phone.strip():
            return False, "O número de telefone não pode estar vazio"
        
        phone = phone.strip()
        
        # Remove common separators
        phone = re.sub(r'[\s\-\(\)\+]', '', phone)
        
        # Check for valid phone number format (digits only)
        if not re.match(r'^\d{10,15}$', phone):
            return False, "Formato de número de telefone inválido"
        
        return True, ""
    
    @staticmethod
    def validate_url(url: str) -> Tuple[bool, str]:
        """
        Validate URL format
        
        Args:
            url: URL to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not url or not url.strip():
            return False, "A URL não pode estar vazia"
        
        url = url.strip()
        
        # Basic URL regex
        url_regex = r'^https?://[^\s/$.?#].[^\s]*$'
        
        if not re.match(url_regex, url):
            return False, "Formato de URL inválido"
        
        return True, ""
    
    @staticmethod
    def validate_date_format(date_str: str) -> Tuple[bool, str]:
        """
        Validate date format
        
        Args:
            date_str: Date string to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not date_str or not date_str.strip():
            return False, "A data não pode estar vazia"
        
        date_str = date_str.strip()
        
        # Check for ISO format
        try:
            from datetime import datetime
            datetime.fromisoformat(date_str)
            return True, ""
        except ValueError:
            return False, "Formato de data inválido. Use YYYY-MM-DD"
    
    @staticmethod
    def validate_timezone(timezone: str) -> Tuple[bool, str]:
        """
        Validate timezone format
        
        Args:
            timezone: Timezone to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not timezone or not timezone.strip():
            return False, "O fuso horário não pode estar vazio"
        
        timezone = timezone.strip()
        
        # Check for valid timezone format
        if not re.match(r'^[+-]\d{1,2}:\d{2}$', timezone):
            return False, "Formato de fuso horário inválido. Use ±HH:MM"
        
        return True, ""
    
    @staticmethod
    def validate_color(color: str) -> Tuple[bool, str]:
        """
        Validate color format
        
        Args:
            color: Color to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if<create_file>
<path>utils/validators.py</path>
<content>"""
Input validation utilities for weather application
"""

import re
from typing import Tuple, Optional


class InputValidator:
    """Validates user inputs for the weather application"""

    @staticmethod
    def validate_city_name(city: str) -> Tuple[bool, Optional[str]]:
        """
        Validate city name input

        Args:
            city: City name string

        Returns:
            Tuple of (is_valid, error_message)
        """
        if not city:
            return False, "O nome da cidade não pode estar vazio."
        if len(city) < 2:
            return False, "O nome da cidade deve ter pelo menos 2 caracteres."
        if not re.match(r"^[a-zA-ZÀ-ÿ\s\-]+$", city):
            return False, "O nome da cidade contém caracteres inválidos."
        return True, None
