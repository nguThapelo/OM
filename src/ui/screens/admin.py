"""
👑 ADMIN PANEL - USER MANAGEMENT
Production multi-user management
"""
import customtkinter as ctk
from tkinter import messagebox
from src.core.database import SecureDatabase

class AdminScreen:
    """COMPLETE ADMIN DASHBOARD"""
    
    def __init__(self, parent, database: SecureDatabase):
        self.db = database
        self._build_admin_ui(parent)
    
    def _build_admin_ui(self, parent):
        title = ctk.CTkLabel(
            parent,
            text="👑 ADMIN PANEL\nUser & System Management",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=40)
        
        # NEW USER FORM
        form_frame = ctk.CTkFrame(parent)
        form_frame.pack(pady=20, padx=60, fill="x")
        
        ctk.CTkLabel(form_frame, text="Create New Spaza Owner", 
                    font=ctk.CTkFont(size=24, bold=True)).pack(pady=30)
        
        ctk.CTkLabel(form_frame, text="Username", font=ctk.CTkFont(size=16, bold=True)).pack(pady=10)
        self.admin_username = ctk.CTkEntry(form_frame, height=45)
        self.admin_username.pack(pady=10, padx=40, fill="x")
        
        ctk.CTkLabel(form_frame, text="Password", font=ctk.CTkFont(size=16, bold=True)).pack(pady=10)
        self.admin_password = ctk.CTkEntry(form_frame, show="*", height=45)
        self.admin_password.pack(pady=10, padx=40, fill="x")
        
        create_btn = ctk.CTkButton(
            form_frame,
            text="👤 CREATE USER",
            height=50,
            fg_color="orange",
            font=ctk.CTkFont(size=18, weight="bold"),
            command=self._create_user
        )
        create_btn.pack(pady=40)
    
    def _create_user(self):
        """CREATE NEW USER IN ADMIN"""
        username = self.admin_username.get().strip()
        password = self.admin_password.get()
        
        if self.db.register_user(username, password, "user"):
            messagebox.showinfo("✅ SUCCESS", f"User '{username}' created!")
            self.admin_username.delete(0, "end")
            self.admin_password.delete(0, "end")
        else:
            messagebox.showerror("❌ ERROR", "Username already exists!")
