"""
🏛️ STOKVEL APP - PERFECT SIDEBAR INSIDE APP
✅ Sidebar stays FULLY inside + Proper content positioning
"""
import customtkinter as ctk
from tkinter import simpledialog, messagebox
from typing import Optional, Dict
from src.core.database import SecureDatabase

class StokvelApp:
    def __init__(self, database: SecureDatabase):
        self.db = database
        self.current_user: Optional[Dict] = None
        self.sidebar_collapsed = True
        
        # Setup window
        self.root = ctk.CTk()
        ctk.set_appearance_mode("dark")
        self.root.title("Local Finance Hub")
        self.root.geometry("1200x800")
        self.root.minsize(1100, 700)
        
        # ✅ MAIN LAYOUT FRAME - Everything inside this
        self.main_layout = ctk.CTkFrame(self.root, fg_color="#0f0f0f")
        self.main_layout.pack(fill="both", expand=True)
        
        # Navigation
        self.sidebar = None
        self.navbar = None
        self.content_area = None
        self.nav_buttons = []
        self.nav_items = []
        
        self.show_login()
    
    def _build_navbar(self):
        """Compact navbar"""
        if self.navbar:
            self.navbar.destroy()
            
        self.navbar = ctk.CTkFrame(self.main_layout, height=60, fg_color="#1a1a1a")
        self.navbar.pack(fill="x")
        self.navbar.pack_propagate(False)
        
        # Toggle button
        self.toggle_btn = ctk.CTkButton(
            self.navbar, text="☰", width=50, height=40,
            fg_color="transparent", hover_color="#3b82f6",
            text_color="#9ca3af", font=ctk.CTkFont(18, weight="bold"),
            command=self.toggle_sidebar
        )
        self.toggle_btn.pack(side="left", padx=20, pady=10)
        
        # Title
        ctk.CTkLabel(self.navbar, text="Local Finance Hub", 
                    font=ctk.CTkFont(18, weight="bold"), 
                    text_color="#e5e7eb").pack(side="left", padx=10, pady=10)
        
        # User info
        if self.current_user:
            self.user_label = ctk.CTkLabel(
                self.navbar, text=f"👤 {self.current_user['username']}", 
                font=ctk.CTkFont(13), text_color="#9ca3af"
            )
            self.user_label.pack(side="right", padx=20, pady=10)
            
            ctk.CTkButton(self.navbar, text="Logout", width=90, height=40, 
                         fg_color="#ef4444", hover_color="#dc2626", 
                         text_color="white", font=ctk.CTkFont(12, weight="bold"),
                         command=self.logout).pack(side="right", padx=10, pady=10)
    
    def toggle_sidebar(self):
        """Toggle sidebar - PERFECTLY CONTAINED"""
        if not self.sidebar:
            return
            
        if self.sidebar_collapsed:
            # EXPAND
            self.sidebar.configure(width=260)
            self.toggle_btn.configure(text="◀")
            self.content_area.place_configure(x=260)
            self._show_sidebar_text()
            self.sidebar_collapsed = False
        else:
            # COLLAPSE
            self.sidebar.configure(width=60)
            self.toggle_btn.configure(text="☰")
            self.content_area.place_configure(x=60)
            self._hide_sidebar_text()
            self.sidebar_collapsed = True
    
    def _show_sidebar_text(self):
        """Show full navigation text"""
        if hasattr(self, 'sidebar_header'):
            self.sidebar_header.configure(text="📋 Navigation")
        for i, btn in enumerate(self.nav_buttons):
            btn.configure(font=ctk.CTkFont(13), text=self.nav_items[i][0])
    
    def _hide_sidebar_text(self):
        """Hide text - icons only"""
        if hasattr(self, 'sidebar_header'):
            self.sidebar_header.configure(text="")
        for btn in self.nav_buttons:
            btn.configure(font=ctk.CTkFont(1), text="")
    
    def _build_sidebar(self):
        """✅ PERFECT SIDEBAR - FULL HEIGHT INSIDE APP"""
        if self.sidebar:
            self.sidebar.destroy()
        
        # Sidebar - FULL HEIGHT, PERFECTLY POSITIONED
        self.sidebar = ctk.CTkFrame(
            self.main_layout, 
            width=60,  # Start collapsed
            fg_color="#1e1e2e",  # Beautiful dark blue-gray
            corner_radius=0
        )
        self.sidebar.place(x=0, y=60, relwidth=0.22, relheight=0.935)  # ✅ FULL HEIGHT
        
        # Header
        self.sidebar_header = ctk.CTkLabel(
            self.sidebar, text="", font=ctk.CTkFont(15, weight="bold"), 
            text_color="#e5e7eb"
        )
        self.sidebar_header.pack(pady=(20, 15), padx=20, anchor="w")
        
        # Navigation items
        self.nav_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("👑 Admin", self.show_admin),
            ("👥 Stokvel", self.show_stokvel),
            ("🏪 Spaza", self.show_spaza),
            ("💳 Credit", self.show_credit),
            ("📋 Reports", self.show_reports),
        ]
        
        nav_frame = ctk.CTkScrollableFrame(self.sidebar, fg_color="transparent")
        nav_frame.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.nav_buttons = []
        for text, cmd in self.nav_items:
            btn = ctk.CTkButton(
                nav_frame, text="", height=48, fg_color="transparent",
                hover_color="#3b82f6", text_color="#a0a0a0",
                corner_radius=8, font=ctk.CTkFont(1),
                command=cmd, anchor="w", border_width=0
            )
            btn.pack(fill="x", pady=4, padx=10)
            self.nav_buttons.append(btn)
    
    def _clear_content_area(self):
        """Clear ONLY content - sidebar/navbar stay inside"""
        if self.content_area:
            self.content_area.destroy()
        
        # Content area - positioned AFTER sidebar
        self.content_area = ctk.CTkFrame(
            self.main_layout, 
            fg_color="#0f0f0f",
            corner_radius=0
        )
        x_pos = 60 if self.sidebar_collapsed else 260
        self.content_area.place(x=x_pos, y=60, relwidth=0.78, relheight=0.935)
    
    def show_login(self):
        """Login screen - FULL SCREEN"""
        # Clear everything
        if self.navbar:
            self.navbar.destroy()
        if self.sidebar:
            self.sidebar.place_forget()
        self._clear_content_area()
        self.current_user = None
        
        # Full login screen
        login_frame = ctk.CTkFrame(self.main_layout, fg_color="#0f0f0f")
        login_frame.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Lazy import
        from src.ui.screens.login import LoginScreen
        LoginScreen(login_frame, self.db, self.on_login_success)
    
    def show_register(self):
        """Register screen"""
        self._clear_content_area()
        from src.ui.screens.register import RegisterScreen
        RegisterScreen(self.content_area, self.db, self.on_register_success)
    
    def show_dashboard(self):
        """Dashboard"""
        self._clear_content_area()
        from src.ui.screens.dashboard import DashboardScreen
        DashboardScreen(self.content_area, self.current_user, self.db)
    
    def show_admin(self):
        """Admin"""
        self._clear_content_area()
        from src.ui.screens.admin import AdminScreen
        AdminScreen(self.content_area, self.db, self.current_user)
    
    def show_stokvel(self):
        """Stokvel"""
        self._clear_content_area()
        from src.ui.screens.stokvel import StokvelScreen
        StokvelScreen(self.content_area, self.current_user, self.db)
    
    def show_spaza(self):
        """Spaza"""
        self._clear_content_area()
        from src.ui.screens.spaza import SpazaScreen
        SpazaScreen(self.content_area, self.current_user, self.db)
    
    def show_credit(self):
        """Credit"""
        self._clear_content_area()
        from src.ui.screens.credit import CreditScreen
        CreditScreen(self.content_area, self.current_user)
    
    def show_reports(self):
        """Reports"""
        self._clear_content_area()
        from src.ui.screens.reports import ReportsScreen
        ReportsScreen(self.content_area, self.current_user, self.db)
    
    def on_login_success(self, user_data: Dict, master_key: str):
        """Login success"""
        self.current_user = user_data
        self.db.initialize_encryption(master_key)
        self._build_navbar()
        self._build_sidebar()
        self.show_dashboard()
    
    def on_register_success(self, username: str, password: str):
        self.on_login_success({"id": 2, "username": username, "role": "user"}, "tempkey123")
    
    def logout(self):
        self.current_user = None
        self.show_login()
    
    def run(self):
        self.root.mainloop()
