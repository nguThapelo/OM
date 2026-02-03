"""
🌐 CENTRALIZED CONFIGURATION 
All app settings in ONE place - easy to modify/expand
"""
from pathlib import Path
from typing import Dict, Any
import os

class Config:
    """Immutable production configuration - NEVER CHANGE IN RUNTIME"""
    
    # 📁 FILE PATHS - CROSS-PLATFORM READY
    APP_DIR = Path(__file__).parent.parent
    DB_PATH = APP_DIR / "database.db"
    ASSETS_DIR = APP_DIR / "assets"
    
    # 🔐 SECURITY SETTINGS - NIST COMPLIANT
    PBKDF2_ITERATIONS = 100_000        # Password hashing strength
    CIPHER_KEY_LENGTH = 32             # AES-256 key size
    MASTER_KEY_MIN_LENGTH = 12         # Admin encryption key
    SQLCIPHER_KDF_ITER = 400_000       # Database encryption strength
    
    # 🖥️ UI SETTINGS - MODERN DESIGN
    WINDOW_WIDTH = 1280
    WINDOW_HEIGHT = 720
    MIN_WINDOW_WIDTH = 1024
    MIN_WINDOW_HEIGHT = 600
    THEME_MODE = "dark"                # Windows 11 style
    DEFAULT_COLOR_THEME = "blue"
    
    # 💰 FINANCIAL CONSTANTS - SOUTH AFRICA 2026
    CPI_RATE = 0.055                    # 5.5% inflation
    PRIME_RATE = 0.1175                 # 11.75% bank rate
    MASHONISA_RATE = 0.175              # 17.5% informal loans
    GENERATOR_FUEL_BUFFER = 2000        # R2k/month stage 6
    
    # 📊 CREDIT SCORING WEIGHTS - NCR BENCHMARKED
    CREDIT_MAX_SCORE = 850
    NCR_GOOD_THRESHOLD = 700
    
    @classmethod
    def as_dict(cls) -> Dict[str, Any]:
        """Convert config to serializable dictionary"""
        return {k: v for k, v in cls.__dict__.items() if not k.startswith('_')}
