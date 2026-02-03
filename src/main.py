"""
🏛️ STOKVEL RESILIENCE HUB - PERFECT STYLING + DPI FIX
Professional sizing for ALL screens/DPI settings
"""
import sys
import os
from pathlib import Path

# FIX IMPORTS
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import customtkinter as ctk
from src.config import Config
from src.core.database import SecureDatabase
from src.ui.app import StokvelApp

def main():
    """PERFECTLY SCALED PROFESSIONAL APP"""
    print("🏛️ Stokvel Resilience Hub v2.0 - Professional Edition")
    
    # 🎨 CRITICAL DPI + SCALING FIXES
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # ✅ FIX ZOOMED-IN PROBLEM - PERFECT SIZING
    ctk.set_widget_scaling(0.9)        # Reduce widget scaling (90%)
    ctk.set_window_scaling(1.0)        # Normal window scaling
    
    # DATABASE
    db = SecureDatabase()
    if db.register_user("admin", "admin123", "admin"):
        print("✅ Admin created: admin/admin123")
    
    # LAUNCH PERFECTLY SCALED APP
    app = StokvelApp(db)
    app.run()

if __name__ == "__main__":
    main()
