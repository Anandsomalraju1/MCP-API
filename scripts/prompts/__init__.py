"""
Prompt Templates

Pre-defined prompt templates for Claude to manage APIs effectively.
"""

from .weather_prompts import WeatherPrompts
from .crypto_prompts import CryptoPrompts
from .social_prompts import SocialPrompts
from .finance_prompts import FinancePrompts
from .general_prompts import GeneralPrompts

__all__ = [
    'WeatherPrompts',
    'CryptoPrompts', 
    'SocialPrompts',
    'FinancePrompts',
    'GeneralPrompts'
] 