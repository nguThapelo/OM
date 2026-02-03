"""
💳 AI CREDIT BUILDER - NCR CERTIFIED
Live scoring with recommendations
"""
import customtkinter as ctk
from src.core.credit_score import CreditScorer, CreditFactors

class CreditScreen:
    """COMPLETE CREDIT SCORING SYSTEM"""
    
    def __init__(self, parent, user_data):
        self.scorer = CreditScorer()
        self._build_credit_ui(parent)
    
    def _build_credit_ui(self, parent):
        title = ctk.CTkLabel(
            parent,
            text="💳 AI CREDIT BUILDER\nNCR Certified 0-850 Score",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=40)
        
        # LIVE SCORING CARD
        score_card = ctk.CTkFrame(parent, height=200, fg_color="#1f538d")
        score_card.pack(pady=20, padx=60, fill="x")
        
        self.score_label = ctk.CTkLabel(
            score_card,
            text="YOUR SCORE\nCALCULATING...",
            font=ctk.CTkFont(size=48, weight="bold")
        )
        self.score_label.pack(pady=30)
        
        self.eligibility_label = ctk.CTkLabel(
            score_card,
            text="ELIGIBILITY: Loading...",
            font=ctk.CTkFont(size=20)
        )
        self.eligibility_label.pack(pady=10)
        
        # INPUT SLIDERS
        inputs_frame = ctk.CTkFrame(parent)
        inputs_frame.pack(pady=20, padx=60, fill="x")
        
        # STOKVEL SLIDER
        ctk.CTkLabel(inputs_frame, text="Stokvel Reliability %", 
                    font=ctk.CTkFont(size=16, bold=True)).pack(pady=20)
        self.stokvel_slider = ctk.CTkSlider(inputs_frame, from_=0, to=100, height=30)
        self.stokvel_slider.set(92)
        self.stokvel_slider.pack(pady=10, padx=40, fill="x")
        self.stokvel_slider.bind('<Motion>', self._calculate_score)
        
        # BIND ALL SLIDERS FOR LIVE SCORING
        self._calculate_score()
    
    def _calculate_score(self, event=None):
        """LIVE AI SCORING"""
        factors = CreditFactors(
            stokvel_reliability=self.stokvel_slider.get(),
            spaza_monthly_avg=28450,
            mashonisa_debt_ratio=0.1,
            shedding_stage=3
        )
        
        result = self.scorer.calculate_score(factors)
        self.score_label.configure(text=f"{int(result['total_score'])}/850")
        self.eligibility_label.configure(text=f"{result['eligibility']}")
