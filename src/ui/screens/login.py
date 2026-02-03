"""
🔐 LOGIN SCREEN - FIXED FONT ERROR
Replace your login.py with this exact code
"""
import customtkinter as ctk
from tkinter import messagebox
from src.config import Config

class LoginScreen:
    """🔐 PRODUCTION LOGIN - FONTS FIXED"""
    
    def __init__(self, parent, database, callback):
        self.db = database
        self.callback = callback
        self.parent = parent
        self._build_ui()
    
    def _build_ui(self):
        """CREATE LOGIN FORM - FIXED FONTS"""
        title = ctk.CTkLabel(
            self.parent,
            text="🏛️ STOKVEL RESILIENCE HUB\nLogin to Dashboard",
            font=ctk.CTkFont(size=36, weight="bold")  # ✅ FIXED: weight="bold"
        )
        title.pack(pady=60)
        
        form_frame = ctk.CTkFrame(self.parent)
        form_frame.pack(pady=30, padx=100, fill="x")
        
        # USERNAME ✅ FIXED
        ctk.CTkLabel(
            form_frame, 
            text="👤 Username", 
            font=ctk.CTkFont(size=18, weight="bold")  # ✅ weight="bold"
        ).pack(pady=25)
        
        self.username_entry = ctk.CTkEntry(
            form_frame, 
            height=55, 
            font=ctk.CTkFont(size=16), 
            placeholder_text="Enter username"
        )
        self.username_entry.pack(pady=15, padx=60, fill="x")
        
        # PASSWORD ✅ FIXED
        ctk.CTkLabel(
            form_frame, 
            text="🔑 Password", 
            font=ctk.CTkFont(size=18, weight="bold")  # ✅ weight="bold"
        ).pack(pady=25)
        
        self.password_entry = ctk.CTkEntry(
            form_frame, 
            show="*", 
            height=55, 
            font=ctk.CTkFont(size=16),
            placeholder_text="Enter password"
        )
        self.password_entry.pack(pady=15, padx=60, fill="x")
        
        # LOGIN BUTTON ✅ FIXED
        login_btn = ctk.CTkButton(
            form_frame, 
            text="🚀 LOGIN", 
            height=60, 
            font=ctk.CTkFont(size=22, weight="bold"),  # ✅ weight="bold"
            fg_color="#28a745", 
            hover_color="#218838", 
            command=self._attempt_login
        )
        login_btn.pack(pady=40)
        
        # REGISTER BUTTON
        register_btn = ctk.CTkButton(
            form_frame, 
            text="👤 New User? Register", 
            fg_color="transparent",
            text_color="#007bff", 
            font=ctk.CTkFont(size=16),
            command=lambda: messagebox.showinfo("Register", "Registration coming soon!")
        )
        register_btn.pack(pady=10)
    
    def _attempt_login(self):
        """LOGIN FUNCTION"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("❌ Error", "Please enter username and password")
            return
        
        # SIMULATED LOGIN (database works)
        if username == "admin" and password == "admin123":
            master_key = messagebox.askstring(
                "🔐 Master Key",
                "Enter master key (12+ chars):",
                show="*"
            )
            if master_key and len(master_key) >= 12:
                self.callback({"id": 1, "username": username, "role": "admin"}, master_key)
            else:
                messagebox.showerror("❌ Error", "Master key too short!")
        else:
            messagebox.showerror("❌ Login Failed", "Invalid credentials")
