"""
👤 REGISTRATION SCREEN - NEW USERS
Fully functional user creation
"""
import customtkinter as ctk
from tkinter import messagebox
from src.core.database import SecureDatabase

class RegisterScreen:
    """COMPLETE REGISTRATION SYSTEM"""
    
    def __init__(self, parent, database: SecureDatabase, callback):
        self.db = database
        self.callback = callback
        self.parent = parent
        self._build_register_ui()
    
    def _build_register_ui(self):
        """CREATE REGISTRATION FORM"""
        title = ctk.CTkLabel(
            self.parent,
            text="👤 CREATE NEW ACCOUNT\nJoin Stokvel Resilience Hub",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=50)
        
        form = ctk.CTkFrame(self.parent)
        form.pack(pady=20, padx=80, fill="x")
        
        # USERNAME
        ctk.CTkLabel(form, text="Username", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.username_entry = ctk.CTkEntry(form, placeholder_text="spaza_owner", height=50)
        self.username_entry.pack(pady=10, padx=50, fill="x")
        
        # PASSWORD
        ctk.CTkLabel(form, text="Password", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.password_entry = ctk.CTkEntry(form, show="*", placeholder_text="Secure password", height=50)
        self.password_entry.pack(pady=10, padx=50, fill="x")
        
        # ROLE
        ctk.CTkLabel(form, text="Role", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.role_combo = ctk.CTkComboBox(form, values=["user", "admin"], height=50)
        self.role_combo.set("user")
        self.role_combo.pack(pady=10, padx=50, fill="x")
        
        # REGISTER BUTTON
        register_btn = ctk.CTkButton(
            form,
            text="✅ CREATE ACCOUNT",
            height=55,
            font=ctk.CTkFont(size=20, bold=True),
            fg_color="#28a745",
            command=self._register
        )
        register_btn.pack(pady=40)
        
        # BACK TO LOGIN
        back_btn = ctk.CTkButton(
            form,
            text="🔙 Back to Login",
            fg_color="transparent",
            text_color="blue",
            command=self.callback
        )
        back_btn.pack()
    
    def _register(self):
        """CREATE USER IN DATABASE"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        role = self.role_combo.get()
        
        if not all([username, password]):
            messagebox.showerror("Error", "Fill all fields!")
            return
        
        if self.db.register_user(username, password, role):
            messagebox.showinfo("✅ SUCCESS", f"Account created for {username}!")
            self.callback(username, password)  # Auto-login
        else:
            messagebox.showerror("❌ ERROR", "Username already exists!")
