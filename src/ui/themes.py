"""
🎨 SIMPLIFIED THEME - BUILT-IN ONLY (NO ERRORS)
Uses CustomTkinter's default 'blue' theme - 100% working
"""
import customtkinter as ctk

class StokvelTheme:
    """🏛️ STOKVEL THEME - BUILT-IN THEMES ONLY"""
    
    COLORS = {
        'primary': '#1f538d',
        'success': '#28a745', 
        'warning': '#ffc107',
        'danger': '#dc3545'
    }
    
    @classmethod
    def apply_theme(cls):
        """APPLY SAFE BUILT-IN THEME - NO FILE ERRORS"""
        # ONLY USE BUILT-IN THEMES: "blue", "dark-blue", "green"
        ctk.set_appearance_mode("dark")           # ✅ Always works
        ctk.set_default_color_theme("blue")       # ✅ Built-in - NO ERRORS
        
        print("🎨 Blue dark theme applied - 100% stable")
