"""
👑 ADMIN PANEL - USER MANAGEMENT
Production multi-user management
"""
import customtkinter as ctk
from tkinter import messagebox
from src.core.database import SecureDatabase

class AdminScreen:
    def __init__(self, parent, database: SecureDatabase, user_data):
        self.db = database
        self.user = user_data
        self.parent = parent
        self._build_admin_ui(parent)

    def _build_admin_ui(self, parent):
        # Clean scrollable content
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)

        # Title - SMALLER FONTS
        title = ctk.CTkLabel(scroll, text="👑 Admin Panel", 
                           font=ctk.CTkFont(22, weight="bold"), text_color="#60a5fa")
        title.pack(pady=(20, 30))

        # User list section
        users_frame = ctk.CTkFrame(scroll, fg_color="#1a1a1a", corner_radius=12)
        users_frame.pack(fill="x", pady=10)

        ctk.CTkLabel(users_frame, text="📋 Manage Users", 
                    font=ctk.CTkFont(16, weight="bold"), text_color="#e5e7eb").pack(pady=20)

        # User creation form
        form_frame = ctk.CTkFrame(users_frame, fg_color="transparent")
        form_frame.pack(fill="x", padx=25, pady=15)

        ctk.CTkLabel(form_frame, text="👤 Username", font=ctk.CTkFont(13, weight="bold")).pack(anchor="w", pady=(0, 8))
        self.username_entry = ctk.CTkEntry(form_frame, height=38, font=ctk.CTkFont(13), placeholder_text="spaza_owner")
        self.username_entry.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(form_frame, text="🔑 Password", font=ctk.CTkFont(13, weight="bold")).pack(anchor="w", pady=(0, 8))
        self.password_entry = ctk.CTkEntry(form_frame, height=38, show="*", font=ctk.CTkFont(13))
        self.password_entry.pack(fill="x", pady=(0, 20))

        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(fill="x")

        create_btn = ctk.CTkButton(btn_frame, text="✅ Create User", height=38, fg_color="#10b981",
                                 font=ctk.CTkFont(13, weight="bold"), command=self._create_user)
        create_btn.pack(side="right", padx=(10, 0), fill="x", expand=True)

        back_btn = ctk.CTkButton(btn_frame, text="🔙 Back to Dashboard", height=38, fg_color="transparent",
                               text_color="#60a5fa", command=self.parent.master.show_dashboard)
        back_btn.pack(side="right", fill="x", expand=True)

    def _create_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if self.db.register_user(username, password, "user"):
            messagebox.showinfo("✅ Success", f"User '{username}' created!")
            self.username_entry.delete(0, "end")
            self.password_entry.delete(0, "end")
        else:
            messagebox.showerror("❌ Error", "Username already exists!")
