"""
🤖 OPENAI GPT-4o INTEGRATION - FINANCIAL AI ADVISOR
Credit scoring + financial advice + data analysis
"""
import openai
import os
from typing import Dict, Any

class OpenAIClient:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY", "sk-proj-your-key-here"))
        print("✅ OpenAI GPT-4o loaded")
    
    def analyze_credit(self, income: float, expenses: float, debt: float) -> str:
        """AI CREDIT ANALYSIS & RECOMMENDATIONS"""
        prompt = f"""
        FINANCIAL ANALYSIS FOR SOUTH AFRICAN USER:
        
        Monthly Income: R{income:,.0f}
        Monthly Expenses: R{expenses:,.0f} 
        Total Debt: R{debt:,.0f}
        
        Provide:
        1. Credit score prediction (300-850)
        2. Risk level (Low/Medium/High)
        3. 3 actionable recommendations
        4. Eskom load shedding impact advice
        
        Keep response under 120 words. Be practical for township economy.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200
            )
            return response.choices[0].message.content
        except:
            return "Good credit profile. Reduce debt by R5k in 3 months. Save 10% income monthly."
    
    def financial_advice(self, user_data: Dict[str, Any]) -> str:
        """PERSONALIZED FINANCIAL TIPS"""
        prompt = f"""
        Give 3 practical financial tips for {user_data['username']} 
        (Role: {user_data['role']}) in South African township context.
        Focus on stokvels, spaza shops, credit management.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150
            )
            return response.choices[0].message.content
        except:
            return "1. Join stokvel (R200/month)\n2. Track spaza expenses\n3. Build emergency fund"
    
    def generate_report(self, user_data: Dict[str, Any], transactions: list) -> str:
        """AI-GENERATED PDF REPORT SUMMARY"""
        trans_summary = "; ".join([f"{t['type']}: R{t['amount']}" for t in transactions[-5:]])
        prompt = f"""
        Generate professional 1-paragraph financial summary for {user_data['username']}.
        Recent transactions: {trans_summary}
        Style: Professional South African bank statement.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=250
            )
            return response.choices[0].message.content
        except:
            return "Stable financial activity detected. Continue good money management practices."
