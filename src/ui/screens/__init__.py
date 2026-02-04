"""📱 UI SCREENS - ALL IMPORTS FIXED"""
from .login import LoginScreen
from .register import RegisterScreen  # ✅ ADD THIS LINE
from .dashboard import DashboardScreen
from .stokvel import StokvelScreen
from .spaza import SpazaScreen
from .credit import CreditScreen
from .reports import ReportsScreen
from .admin import AdminScreen

__all__ = ['LoginScreen', 'DashboardScreen', 'RegisterScreen', 'StokvelScreen', 'SpazaScreen', 
           'CreditScreen', 'ReportsScreen', 'AdminScreen']
