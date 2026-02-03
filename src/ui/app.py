"""
🎨 MAIN APP CONTROLLER - FULL SCREEN NAVIGATION
All 7 screens fully integrated
"""
import customtkinter as ctk
from typing import Optional, Dict
from src.config import Config
from src.core.database import SecureDatabase
from src.ui.screens import (
    LoginScreen, DashboardScreen, StokvelScreen, 
    SpazaScreen, CreditScreen, ReportsScreen, AdminScreen
)

class StokvelApp:
    """🏛️ COMPLETE APPLICATION - PRODUCTION READY"""
    
    def __init__(self, database: SecureDatabase):
        self.db = database
        self.current_user: Optional[Dict] = None
        
        # CREATE MAIN WINDOW
        self.root = ctk.CTk()
        self._setup_window()
        self._setup_navigation()
        
        # START WITH LOGIN
        self.show_login()
    
    def _setup_window(self):
        """WINDOWS 11 PRODUCTION WINDOW"""
        self.root.title("🏛️ Stokvel Resilience Hub v2.0")
        self.root.geometry(f"{Config.WINDOW_WIDTH}x{Config.WINDOW_HEIGHT}")
        self.root.minsize(Config.MIN_WINDOW_WIDTH, Config.MIN_WINDOW_HEIGHT)
        self.root.resizable(True, True)
    
    def _setup_navigation(self):
        """PROFESSIONAL SIDEBAR NAVIGATION"""
        # MAIN CONTENT (RIGHT SIDE)
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        
        # NAVIGATION SIDEBAR (LEFT)
        self.nav_frame = ctk.CTkFrame(self.root, width=280)
        self.nav_frame.grid(row=0, column=0, sticky="nswe")
        self.nav_frame.grid_rowconfigure(1, weight=1)
        
        # LOGO + BRANDING
        logo = ctk.CTkLabel(
            self.nav_frame,
            text="🏛️\nSTOKVEL\nRESILIENCE\nHUB\nv2.0",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        logo.grid(row=0, column=0, padx=25, pady=(30, 20))
        
        # NAVIGATION BUTTONS (DISABLED UNTIL LOGIN)
        self.nav_buttons = {}
        nav_config = [
            ("📊 Dashboard", self.show_dashboard),
            ("👥 Stokvel", self.show_stokvel),
            ("🏪 Spaza", self.show_spaza),
            ("💳 Credit Score", self.show_credit),
            ("📋 Reports", self.show_reports),
        ]
        
        for i, (text, callback) in enumerate(nav_config):
            btn = ctk.CTkButton(
                self.nav_frame, text=text, height=50,
                command=callback, state="disabled",
                fg_color="transparent", hover_color="#2b5aa0",
                font=ctk.CTkFont(size=14, weight="bold")
            )
            btn.grid(row=i+1, column=0, padx=20, pady=8, sticky="ew")
            self.nav_buttons[text] = btn
        
        # USER INFO (BOTTOM SIDEBAR)
        self.user_label = ctk.CTkLabel(
            self.nav_frame, text="👤 Login to continue...",
            font=ctk.CTkFont(size=12)
        )
        self.user_label.grid(row=len(nav_config)+1, column=0, pady=(20, 20), padx=20)
    
    def show_login(self):
        """🔐 LOGIN SCREEN"""
        self._clear_main_frame()
        LoginScreen(self.main_frame, self.db, self.on_login_success)
    
    def on_login_success(self, user_data: Dict, master_key: str):
        """LOGIN SUCCESS - ENABLE FULL APP"""
        self.current_user = user_data
        self.db.initialize_encryption(master_key)
        
        # UPDATE UI
        self.user_label.configure(text=f"👤 {user_data['username'].title()}")
        
        # ENABLE NAVIGATION
        for btn in self.nav_buttons.values():
            btn.configure(state="normal")
        
        # ADMIN BUTTON (ROLE BASED)
        if user_data["role"] == "admin":
            admin_btn = ctk.CTkButton(
                self.nav_frame, text="👑 Admin Panel",
                height=50, fg_color="#ff9500", hover_color="#ffb347",
                command=self.show_admin, font=ctk.CTkFont(size=14, weight="bold")
            )
            admin_btn.grid(row=len(self.nav_buttons), column=0, padx=20, pady=8, sticky="ew")
        
        # SHOW DASHBOARD
        self.show_dashboard()
    
    def _clear_main_frame(self):
        """CLEAR MAIN CONTENT AREA"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    # 🔥 ALL SCREENS FULLY IMPLEMENTED
    def show_dashboard(self):
        self._clear_main_frame()
        DashboardScreen(self.main_frame, self.current_user)
    
    def show_stokvel(self):
        self._clear_main_frame()
        StokvelScreen(self.main_frame, self.current_user, self.db)
    
    def show_spaza(self):
        self._clear_main_frame()
        SpazaScreen(self.main_frame, self.current_user)
    
    def show_credit(self):
        self._clear_main_frame()
        CreditScreen(self.main_frame, self.current_user)
    
    def show_reports(self):
        self._clear_main_frame()
        ReportsScreen(self.main_frame, self.current_user)
    
    def show_admin(self):
        self._clear_main_frame()
        AdminScreen(self.main_frame, self.db)
    
    def run(self):
        """START MAIN EVENT LOOP"""
        self.root.mainloop()
