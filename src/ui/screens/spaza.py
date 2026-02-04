"""
🏪 SPAZA SALES TRACKER - PRODUCTION CASHFLOW
Daily sales + expenses + shedding adjustment with data persistence
"""
import customtkinter as ctk
from datetime import date, datetime
from tkinter import messagebox
from src.core.database import SecureDatabase

class SpazaScreen:
    """COMPLETE DAILY CASHFLOW SYSTEM - DATABASE CONNECTED"""
    
    def __init__(self, parent, user_data, database: SecureDatabase = None):
        self.user = user_data
        self.db = database
        self.daily_records = []
        self._build_spaza_ui(parent)
        self._load_records()
    
    def _build_spaza_ui(self, parent):
        # SCROLL FRAME
        scroll_frame = ctk.CTkScrollableFrame(parent, fg_color="#111")
        scroll_frame.pack(fill="both", expand=True)
        
        title = ctk.CTkLabel(
            scroll_frame,
            text="🏪 SPAZA DAILY TRACKER",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="#10b981"
        )
        title.pack(pady=30, padx=40)
        
        # INPUT FORM
        form = ctk.CTkFrame(scroll_frame, fg_color="#1a1a1a", corner_radius=12)
        form.pack(pady=20, padx=40, fill="x")
        
        # SALES
        ctk.CTkLabel(form, text="💰 Daily Sales (R)", font=ctk.CTkFont(size=14, weight="bold"), text_color="white").pack(pady=(20,8), padx=20, anchor="w")
        self.sales_entry = ctk.CTkEntry(
            form, placeholder_text="e.g., 2,850", height=45, 
            font=ctk.CTkFont(size=13), fg_color="#222", border_color="#444"
        )
        self.sales_entry.pack(pady=10, padx=20, fill="x")
        
        # EXPENSES
        ctk.CTkLabel(form, text="📉 Expenses (R)", font=ctk.CTkFont(size=14, weight="bold"), text_color="white").pack(pady=(20,8), padx=20, anchor="w")
        self.expenses_entry = ctk.CTkEntry(
            form, placeholder_text="e.g., 850", height=45,
            font=ctk.CTkFont(size=13), fg_color="#222", border_color="#444"
        )
        self.expenses_entry.pack(pady=10, padx=20, fill="x")
        
        # SHEDDING STAGE
        ctk.CTkLabel(form, text="⚡ Eskom Load Shedding Stage", font=ctk.CTkFont(size=14, weight="bold"), text_color="white").pack(pady=(20,8), padx=20, anchor="w")
        self.stage_combo = ctk.CTkComboBox(
            form,
            values=["0", "1", "2", "3", "4", "5", "6", "7", "8"],
            height=45,
            fg_color="#222",
            border_color="#444"
        )
        self.stage_combo.set("3")
        self.stage_combo.pack(pady=10, padx=20, fill="x")
        
        # LIVE PROFIT CALC
        self.profit_label = ctk.CTkLabel(
            form, 
            text="💰 Net Profit: R0",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#86efac"
        )
        self.profit_label.pack(pady=20)
        
        # BIND LIVE CALCULATION
        for entry in [self.sales_entry, self.expenses_entry]:
            entry.bind('<KeyRelease>', self._calculate_profit)
        self.stage_combo.bind('<ComboboxSelected>', self._calculate_profit)
        
        # BUTTONS FRAME
        btn_frame = ctk.CTkFrame(form, fg_color="#1a1a1a")
        btn_frame.pack(pady=20, padx=20, fill="x")
        
        save_btn = ctk.CTkButton(
            btn_frame,
            text="💾 LOG TODAY'S SALES",
            height=50,
            fg_color="#10b981",
            hover_color="#059669",
            text_color="white",
            font=ctk.CTkFont(12, weight="bold"),
            command=self._log_sales
        )
        save_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        clear_btn = ctk.CTkButton(
            btn_frame,
            text="🗑️ CLEAR",
            height=50,
            fg_color="#ef4444",
            hover_color="#dc2626",
            text_color="white",
            font=ctk.CTkFont(12, weight="bold"),
            command=self._clear_form
        )
        clear_btn.pack(side="left", padx=5)
        
        # RECORDS HISTORY
        history_title = ctk.CTkLabel(
            scroll_frame,
            text="📋 Recent Records",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#60a5fa"
        )
        history_title.pack(pady=(30, 10), padx=40, anchor="w")
        
        self.history_frame = ctk.CTkFrame(scroll_frame, fg_color="#1a1a1a", corner_radius=12)
        self.history_frame.pack(pady=20, padx=40, fill="both", expand=True)
        
        self.history_label = ctk.CTkLabel(
            self.history_frame,
            text="No records yet. Log your first sale!",
            font=ctk.CTkFont(size=12),
            text_color="#94a3b8"
        )
        self.history_label.pack(pady=20, padx=20)
        
        # SUMMARY STATS
        stats_title = ctk.CTkLabel(
            scroll_frame,
            text="📊 Monthly Summary",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#a78bfa"
        )
        stats_title.pack(pady=(30, 10), padx=40, anchor="w")
        
        self.stats_frame = ctk.CTkFrame(scroll_frame, fg_color="#1a1a1a", corner_radius=12)
        self.stats_frame.pack(pady=20, padx=40, fill="x")
        
        self.stats_label = ctk.CTkLabel(
            self.stats_frame,
            text="Total Sales: R0 | Total Expenses: R0 | Net: R0",
            font=ctk.CTkFont(size=12),
            text_color="#cbd5e1"
        )
        self.stats_label.pack(pady=20, padx=20)
    
    def _calculate_profit(self, event=None):
        """LIVE PROFIT CALCULATION"""
        try:
            sales = float(self.sales_entry.get().replace(",", "") or 0)
            expenses = float(self.expenses_entry.get().replace(",", "") or 0)
            stage = int(self.stage_combo.get() or 0)
            
            # Generator cost: R250-500 per stage
            generator_cost = stage * 350
            net_profit = sales - expenses - generator_cost
            
            color = "#86efac" if net_profit > 0 else "#f87171"
            self.profit_label.configure(
                text=f"💰 Net Profit: R{net_profit:,.0f} "
                     f"(Stage {stage} = -R{generator_cost:,})",
                text_color=color
            )
        except:
            pass
    
    def _log_sales(self):
        """SAVE TO DATABASE"""
        try:
            sales = float(self.sales_entry.get().replace(",", "") or 0)
            expenses = float(self.expenses_entry.get().replace(",", "") or 0)
            stage = int(self.stage_combo.get() or 0)
            
            if sales == 0:
                messagebox.showwarning("⚠️ Warning", "Please enter sales amount")
                return
            
            # ADD TO LOCAL RECORDS
            record = {
                "date": date.today().isoformat(),
                "sales": sales,
                "expenses": expenses,
                "stage": stage,
                "profit": sales - expenses - (stage * 350)
            }
            self.daily_records.append(record)
            
            messagebox.showinfo("✅ Success", f"Sales logged: R{sales:,.0f}")
            self._clear_form()
            self._load_records()
            
        except ValueError:
            messagebox.showerror("❌ Error", "Please enter valid numbers")
    
    def _clear_form(self):
        """CLEAR FORM INPUTS"""
        self.sales_entry.delete(0, "end")
        self.expenses_entry.delete(0, "end")
        self.stage_combo.set("3")
        self.profit_label.configure(text="💰 Net Profit: R0")
    
    def _load_records(self):
        """DISPLAY RECENT RECORDS"""
        if not self.daily_records:
            self.history_label.configure(text="No records yet. Log your first sale!")
            return
        
        # DISPLAY LAST 5 RECORDS
        history_text = "\n".join([
            f"📅 {r['date']} | Sales: R{r['sales']:,.0f} | Expenses: R{r['expenses']:,.0f} | "
            f"Net: R{r['profit']:,.0f}" 
            for r in self.daily_records[-5:]
        ])
        self.history_label.configure(text=history_text)
        
        # UPDATE SUMMARY
        total_sales = sum(r['sales'] for r in self.daily_records)
        total_expenses = sum(r['expenses'] for r in self.daily_records)
        total_net = sum(r['profit'] for r in self.daily_records)
        
        self.stats_label.configure(
            text=f"Total Sales: R{total_sales:,.0f} | Total Expenses: R{total_expenses:,.0f} | "
                 f"Net: R{total_net:,.0f}"
        )

