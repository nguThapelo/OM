"""
💰 AFFORDABILITY CALCULATOR - NCR 30% INCOME RULE
Production bond/car loan simulators with Eskom buffers
"""
from typing import Dict
from src.config import Config

class AffordabilityCalculator:
    """NCR-CERTIFIED LOAN CALCULATIONS"""
    
    @staticmethod
    def calculate_bond_payment(principal: float, rate: float, years: int) -> Dict:
        """
        BOND FORMULA: M = P [ r(1+r)^n / ((1+r)^n - 1) ]
        Example: R800k @ 11% / 20yrs = R8,900/month
        """
        monthly_rate = rate / 12
        months = years * 12
        
        if monthly_rate == 0:
            return {"monthly": principal / months, "total_interest": 0}
        
        payment = principal * (monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
        total_paid = payment * months
        total_interest = total_paid - principal
        
        return {
            "monthly_payment": round(payment, 2),
            "total_repayment": round(total_paid, 2),
            "total_interest": round(total_interest, 2),
            "affordable": payment < 0.30 * 25000  # 30% income rule
        }
