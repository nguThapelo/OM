"""
🔐 LOGIN SCREEN - GRAY BACKGROUND + PERFECT ICON
"""
import customtkinter as ctk
from tkinter import simpledialog, messagebox

class LoginScreen:
    def __init__(self, parent, database, callback):
        self.db = database
        self.callback = callback
        self.parent = parent
        self.show_password = False
        self._build_ui()
    
    def _build_ui(self):
        # ✅ GRAY BACKGROUND FRAME - Full screen coverage
        bg_frame = ctk.CTkFrame(
            self.parent, 
            fg_color="#2a2a2a",  # ✅ GRAY BACKGROUND
            corner_radius=0
        )
        bg_frame.pack(fill="both", expand=True)
        
        # Centered card - Slightly lighter gray
        card = ctk.CTkFrame(
            bg_frame, 
            fg_color="#36393f",  # ✅ LIGHTER GRAY CARD
            width=420, 
            height=500, 
            corner_radius=20, 
            border_width=2, 
            border_color="#4a5568"
        )
        card.pack(expand=True, pady=60)
        card.pack_propagate(False)
        
        # Title
        ctk.CTkLabel(
            card, 
            text="Local Finance Hub", 
            font=ctk.CTkFont(26, weight="bold"), 
            text_color="#e2e8f0"
        ).pack(pady=(35, 12))
        
        ctk.CTkLabel(
            card, 
            text="Secure Login", 
            font=ctk.CTkFont(14), 
            text_color="#a0aec0"
        ).pack(pady=(0, 35))
        
        # Form
        form = ctk.CTkFrame(card, fg_color="transparent")
        form.pack(fill="x", padx=35, pady=10)
        
        # Username
        ctk.CTkLabel(
            form, 
            text="👤 Username", 
            font=ctk.CTkFont(14, weight="bold"), 
            text_color="#e2e8f0"
        ).pack(anchor="w", pady=(0, 12))
        
        self.username_entry = ctk.CTkEntry(
            form, 
            height=44, 
            font=ctk.CTkFont(14), 
            fg_color="#4a5568", 
            border_color="#636c72", 
            placeholder_text="Please type in username...",
            placeholder_text_color="#a0aec0"
        )
        self.username_entry.pack(fill="x", pady=(0, 25))
        
        # Password with ✅ PERFECT ICON BUTTON
        ctk.CTkLabel(
            form, 
            text="🔑 Password", 
            font=ctk.CTkFont(14, weight="bold"), 
            text_color="#e2e8f0"
        ).pack(anchor="w", pady=(0, 12))
        
        pw_frame = ctk.CTkFrame(
            form, 
            fg_color="#4a5568", 
            height=44, 
            corner_radius=10,
            border_width=1,
            border_color="#636c72"
        )
        pw_frame.pack(fill="x", pady=(0, 30))
        pw_frame.pack_propagate(False)
        
        # Password entry
        self.password_entry = ctk.CTkEntry(
            pw_frame, 
            height=44, 
            show="*", 
            font=ctk.CTkFont(14),
            fg_color="transparent", 
            placeholder_text="Please type in username...",
            placeholder_text_color="#a0aec0",
            border_width=0
        )
        self.password_entry.pack(side="left", fill="both", expand=True, padx=(15, 0))
        
        # ✅ PERFECT ICON BUTTON - Perfect fit
        self.eye_btn = ctk.CTkButton(
            pw_frame,
            width=30,
            height=30,
            text="👁",
            fg_color="#4a90e2",
            hover_color="#357abd",
            text_color="white",
            font=ctk.CTkFont(16, weight="bold"),
            corner_radius=10,
            border_width=0,
            command=self._toggle_password,
            anchor="center"
        )
        self.eye_btn.pack(side="right", padx=12)
        
        # Error label
        self.error_label = ctk.CTkLabel(
            form, 
            text="", 
            text_color="#f56565", 
            font=ctk.CTkFont(13)
        )
        self.error_label.pack(anchor="w", pady=(0, 25))
        
        # Buttons
        btn_frame = ctk.CTkFrame(form, fg_color="transparent")
        btn_frame.pack(fill="x")
        
        # Login button
        self.login_btn = ctk.CTkButton(
            btn_frame, 
            text="🚀 Login", 
            height=48, 
            fg_color="#4A5568",
            hover_color="#357abd",
            text_color="white",
            font=ctk.CTkFont(14, weight="bold"), 
            corner_radius=12,
            command=self._attempt_login
        )
        self.login_btn.pack(fill="x", pady=(0, 12))
        
        # Register button
        self.register_btn = ctk.CTkButton(
            btn_frame, 
            text="👤 New User? Register", 
            height=40, 
            fg_color="transparent", 
            text_color="#63b3ed",
            hover_color="#4299e1", 
            font=ctk.CTkFont(13),
            command=self._show_register
        )
        self.register_btn.pack(fill="x")
    
    def _show_register(self):
        """Navigate to register - FIXED"""
        widget = self.parent
        while widget:
            if hasattr(widget, 'show_register'):
                widget.show_register()
                return
            widget = getattr(widget, 'master', None)
        messagebox.showinfo("Info", "Register screen available after login!")
    
    def _toggle_password(self):
        """Toggle password visibility"""
        self.show_password = not self.show_password
        self.password_entry.configure(show="" if self.show_password else "*")
        self.eye_btn.configure(text="🙈" if self.show_password else "👁")
    
    def _attempt_login(self):
        """Handle login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            self.error_label.configure(text="Please enter username and password")
            return
        
        self.error_label.configure(text="")
        self.login_btn.configure(state="disabled", text="⏳ LOGGING IN...")
        self.parent.after(1200, lambda: self._process_login(username, password))
    
    def _process_login(self, username, password):
        """Process login"""
        self.login_btn.configure(state="normal", text="🚀 Login")
        
        if username == "admin" and password == "admin123":
            master_key = simpledialog.askstring(
                "🔐 Master Key", 
                "Enter master key (12+ chars):", 
                show="*", 
                parent=self.parent
            )
            if master_key and len(master_key) >= 12:
                self.callback({"id": 1, "username": username, "role": "admin"}, master_key)
            else:
                self.error_label.configure(text="Master key must be 12+ characters")
        else:
            self.error_label.configure(text="❌ Invalid credentials")
