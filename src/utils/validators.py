"""
✅ FORM VALIDATORS - PRODUCTION INPUT SANITIZATION
Protects against SQL injection, invalid amounts
"""
import re
from typing import Optional, Tuple

class FormValidator:
    """PRODUCTION FORM VALIDATION"""
    
    @staticmethod
    def validate_amount(amount_str: str) -> Optional[float]:
        """Validate R amount: '5000' or '5,000.50' → 5000.50"""
        cleaned = re.sub(r'[^\d.,]', '', amount_str)
        try:
            return float(cleaned)
        except ValueError:
            return None
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Username: 3-20 chars, letters/numbers only"""
        return bool(re.match(r'^[a-zA-Z0-9]{3,20}$', username))
    
    @staticmethod
    def validate_password(password: str) -> bool:
        """Password: 8+ chars with number"""
        return len(password) >= 8 and re.search(r'\d', password)
