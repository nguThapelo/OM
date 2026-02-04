"""
📊 DASHBOARD SCREEN - 100% WORKING
"""
import customtkinter as ctk
from typing import Dict, Optional

class DashboardScreen:
    def __init__(self, parent, current_user: Optional[Dict], database):
        self.parent = parent
        self.current_user = current_user
        self.db = database
        self._build_dashboard()
    
    def _build_dashboard(self):
        """✅ Build dashboard INSIDE parent frame"""
        # Clear parent first
        for widget in self.parent.winfo_children():
            widget.destroy()
        
        # Main title
        title = ctk.CTkLabel(
            self.parent,
            text="📊 Dashboard Overview",
            font=ctk.CTkFont(28, weight="bold"),
            text_color="#e5e7eb"
        )
        title.pack(pady=(30, 20))
        
        # Stats cards row
        stats_frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        stats_frame.pack(fill="x", padx=30, pady=10)
        
        # 4 stat cards
        stats = [
            ("💰 Total Revenue", "R 45,230", "#10b981"),
            ("👥 Active Members", "127", "#3b82f6"),
            ("🏪 Transactions", "892", "#f59e0b"),
            ("📈 Growth", "+12.5%", "#ef4444")
        ]
        
        for i, (label, value, color) in enumerate(stats):
            card = ctk.CTkFrame(
                stats_frame,
                fg_color=color,
                width=280,
                height=120,
                corner_radius=15
            )
            card.grid(row=0, column=i, padx=15, pady=10, sticky="nsew")
            card.grid_propagate(False)
            
            # Card content
            ctk.CTkLabel(
                card, text=label,
                font=ctk.CTkFont(14, weight="bold"),
                text_color="white"
            ).pack(pady=(20, 10), anchor="w", padx=20)
            
            ctk.CTkLabel(
                card, text=value,
                font=ctk.CTkFont(24, weight="bold"),
                text_color="white"
            ).pack(anchor="w", padx=20)
        
        stats_frame.grid_columnconfigure((0,1,2,3), weight=1)
        
        # Charts section
        charts_title = ctk.CTkLabel(
            self.parent,
            text="📈 Recent Activity",
            font=ctk.CTkFont(22, weight="bold"),
            text_color="#e5e7eb"
        )
        charts_title.pack(pady=(40, 20))
        
        # Charts row
        charts_frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        charts_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
        # Left chart
        chart1_frame = ctk.CTkFrame(
            charts_frame,
            fg_color="#1e1e2e",
            width=600,
            height=350,
            corner_radius=15
        )
        chart1_frame.pack(side="left", fill="both", expand=True, padx=(0, 15), pady=10)
        
        ctk.CTkLabel(
            chart1_frame,
            text="💳 Recent Transactions",
            font=ctk.CTkFont(18, weight="bold"),
            text_color="#e5e7eb"
        ).pack(pady=(25, 15), padx=25, anchor="w")
        
        # Fake chart content
        chart_content = ctk.CTkTextbox(
            chart1_frame,
            fg_color="#2a2a2a",
            text_color="#a0a0a0",
            font=ctk.CTkFont(12)
        )
        chart_content.pack(fill="both", expand=True, padx=25, pady=(0, 25))
        chart_content.insert("0.0", "📊 Revenue Trend (Last 30 days)\n\n" +
                           "• Jan 15: R 2,340 (+12%)\n" +
                           "• Jan 20: R 3,120 (+8%)\n" +
                           "• Jan 25: R 4,560 (+15%)\n" +
                           "• Feb 1:  R 5,210 (+14%)\n\n" +
                           "📈 Overall growth: +23.4%")
        chart_content.configure(state="disabled")
        
        # Right chart
        chart2_frame = ctk.CTkFrame(
            charts_frame,
            fg_color="#1e1e2e",
            width=400,
            height=350,
            corner_radius=15
        )
        chart2_frame.pack(side="right", fill="both", expand=True, padx=15, pady=10)
        
        ctk.CTkLabel(
            chart2_frame,
            text="👥 Member Activity",
            font=ctk.CTkFont(18, weight="bold"),
            text_color="#e5e7eb"
        ).pack(pady=(25, 15), padx=25, anchor="w")
        
        # Fake activity content
        activity_content = ctk.CTkTextbox(
            chart2_frame,
            fg_color="#2a2a2a",
            text_color="#a0a0a0",
            font=ctk.CTkFont(12)
        )
        activity_content.pack(fill="both", expand=True, padx=25, pady=(0, 25))
        activity_content.insert("0.0", "👥 Active Members\n\n" +
                              "• New members: 12\n" +
                              "• Active stokvels: 8\n" +
                              "• Pending payments: 3\n" +
                              "• Top contributor: Sarah M.\n\n" +
                              "🎯 Goal: 150 members")
        activity_content.configure(state="disabled")
        
        # Welcome message
        welcome = ctk.CTkLabel(
            self.parent,
            text=f"Welcome back, {self.current_user['username']} 👋",
            font=ctk.CTkFont(16),
            text_color="#9ca3af"
        )
        welcome.pack(pady=(20, 0))
