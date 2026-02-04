"""
👤 REGISTRATION SCREEN - FIXED VERSION
"""
import customtkinter as ctk
from tkinter import messagebox
from src.core.database import SecureDatabase

class RegisterScreen:
    """👤 REGISTRATION - FIXED"""
    
    def __init__(self, parent, database: SecureDatabase, callback):
        self.db = database
        self.callback = callback
        self.parent = parent
        self.show_password = False
        self.show_confirm_password = False
        
        self._build_register_ui()
    
    def _build_register_ui(self):
        # Main card
        main_card = ctk.CTkFrame(self.parent, fg_color="#2b2b2b", corner_radius=16)
        main_card.pack(expand=True, fill="both", padx=100, pady=60)
        
        # Title
        title = ctk.CTkLabel(
            main_card,
            text="👤 CREATE NEW ACCOUNT",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="#60a5fa"
        )
        title.pack(pady=40)
        
        # Form frame
        form_frame = ctk.CTkFrame(main_card, fg_color="#2b2b2b")
        form_frame.pack(fill="both", expand=True, padx=60, pady=20)
        
        # USERNAME
        ctk.CTkLabel(form_frame, text="👤 Username", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20, anchor="w")
        self.username_entry = ctk.CTkEntry(form_frame, height=50, font=ctk.CTkFont(size=16), placeholder_text="spaza_owner")
        self.username_entry.pack(fill="x", pady=10)
        
        # PASSWORD
        ctk.CTkLabel(form_frame, text="🔑 Password", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20, anchor="w")
        pw_frame = ctk.CTkFrame(form_frame, fg_color="#2b2b2b", height=50)
        pw_frame.pack(fill="x", pady=10)
        pw_frame.pack_propagate(False)
        
        self.password_entry = ctk.CTkEntry(pw_frame, height=50, show="*" if not self.show_password else "", font=ctk.CTkFont(size=16))
        self.password_entry.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.pw_toggle = ctk.CTkButton(pw_frame, text="👁️", width=60, fg_color="#3b82f6", command=self._toggle_password)
        self.pw_toggle.pack(side="right")
        
        # CONFIRM PASSWORD
        ctk.CTkLabel(form_frame, text="🔐 Confirm Password", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20, anchor="w")
        confirm_frame = ctk.CTkFrame(form_frame, fg_color="#2b2b2b", height=50)
        confirm_frame.pack(fill="x", pady=10)
        confirm_frame.pack_propagate(False)
        
        self.confirm_password_entry = ctk.CTkEntry(confirm_frame, height=50, show="*", font=ctk.CTkFont(size=16))
        self.confirm_password_entry.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.confirm_toggle = ctk.CTkButton(confirm_frame, text="👁️", width=60, fg_color="#3b82f6", command=self._toggle_confirm_password)
        self.confirm_toggle.pack(side="right")
        
        # ROLE
        ctk.CTkLabel(form_frame, text="🎭 Role", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20, anchor="w")
        self.role_combo = ctk.CTkComboBox(form_frame, values=["user", "admin"])
        self.role_combo.set("user")
        self.role_combo.pack(fill="x", pady=10)
        
        # BUTTONS
        buttons_frame = ctk.CTkFrame(form_frame, fg_color="#2b2b2b")
        buttons_frame.pack(fill="x", pady=40)
        
        self.register_btn = ctk.CTkButton(buttons_frame, text="✅ CREATE ACCOUNT", height=50, fg_color="#10b981", command=self._register)
        self.register_btn.pack(side="right", padx=(0, 20), fill="x", expand=True)
        
        back_btn = ctk.CTkButton(buttons_frame, text="🔙 Back to Login", fg_color="transparent", text_color="#60a5fa", command=self.callback)
        back_btn.pack(side="right", fill="x", expand=True)
    
    def _toggle_password(self):
        self.show_password = not self.show_password
        self.password_entry.configure(show="" if self.show_password else "*")
        self.pw_toggle.configure(text="🙈" if self.show_password else "👁️")
    
    def _toggle_confirm_password(self):
        self.show_confirm_password = not self.show_confirm_password
        self.confirm_password_entry.configure(show="" if self.show_confirm_password else "*")
        self.confirm_toggle.configure(text="🙈" if self.show_confirm_password else "👁️")
    
    def _register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        role = self.role_combo.get()
        
        if not all([username, password, confirm_password]):
            messagebox.showerror("❌ Error", "Please fill all fields!")
            return
        
        if password != confirm_password:
            messagebox.showerror("❌ Error", "Passwords do not match!")
            return
        
        if self.db.register_user(username, password, role):
            messagebox.showinfo("✅ SUCCESS", f"Account created for {username}!")
            self.callback(username, password)
        else:
            messagebox.showerror("❌ ERROR", "Username already exists!")
