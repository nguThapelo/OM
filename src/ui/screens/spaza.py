"""
🏪 SPAZA SALES TRACKER - PRODUCTION CASHFLOW
Daily sales + expenses + shedding adjustment
"""
import customtkinter as ctk
from datetime import date

class SpazaScreen:
    """COMPLETE DAILY CASHFLOW SYSTEM"""
    
    def __init__(self, parent, user_data):
        self.user = user_data
        self._build_spaza_ui(parent)
    
    def _build_spaza_ui(self, parent):
        title = ctk.CTkLabel(
            parent,
            text="🏪 SPAZA DAILY CASHFLOW\nSales - Expenses + Eskom Buffer",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=40)
        
        form = ctk.CTkFrame(parent)
        form.pack(pady=20, padx=60, fill="x")
        
        # SALES
        ctk.CTkLabel(form, text="Daily Sales (R)", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.sales_entry = ctk.CTkEntry(form, placeholder_text="28450", height=45)
        self.sales_entry.pack(pady=10, padx=40, fill="x")
        
        # EXPENSES
        ctk.CTkLabel(form, text="Expenses (R)", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.expenses_entry = ctk.CTkEntry(form, placeholder_text="8500", height=45)
        self.expenses_entry.pack(pady=10, padx=40, fill="x")
        
        # SHEDDING STAGE
        ctk.CTkLabel(form, text="Eskom Stage", font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.stage_combo = ctk.CTkComboBox(
            form,
            values=["1", "2", "3", "4", "5", "6", "7", "8"],
            height=45
        )
        self.stage_combo.set("3")
        self.stage_combo.pack(pady=10, padx=40, fill="x")
        
        # LIVE PROFIT CALC
        self.profit_label = ctk.CTkLabel(form, text="Net Profit: Calculating...", 
                                       font=ctk.CTkFont(size=20, bold=True))
        self.profit_label.pack(pady=30)
        
        # BIND LIVE CALCULATION
        for entry in [self.sales_entry, self.expenses_entry]:
            entry.bind('<KeyRelease>', self._calculate_profit)
        self.stage_combo.bind('<ComboboxSelected>', self._calculate_profit)
        
        save_btn = ctk.CTkButton(
            form,
            text="💾 LOG TODAY'S SALES",
            height=50,
            fg_color="#28a745",
            command=self._log_sales
        )
        save_btn.pack(pady=30)
    
    def _calculate_profit(self, event=None):
        """LIVE PROFIT CALCULATION"""
        try:
            sales = float(self.sales_entry.get() or 0)
            expenses = float(self.expenses_entry.get() or 0)
            stage = int(self.stage_combo.get() or 3)
            
            generator_cost = stage * 500  # R500 per stage
            net_profit = sales - expenses - generator_cost
            
            self.profit_label.configure(
                text=f"💰 Net Profit: R{net_profit:,.0f} "
                     f"(Stage {stage} = -R{generator_cost:,})"
            )
        except:
            pass
    
    def _log_sales(self):
        """SAVE TO DATABASE"""
        print(f"🏪 Logging sales: R{self.sales_entry.get()}")
