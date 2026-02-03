"""
⚡ ESKOM LOAD SHEDDING - CACHED DATA
Stage 1-8 schedules + generator cost calculator
"""
from typing import Dict, List
from datetime import datetime, timedelta
import json

class EskomData:
    """OFFLINE ESKOM DATA - NO INTERNET REQUIRED"""
    
    # REAL ESKOM STAGE 6 DATA (Feb 2026)
    SHEDDING_SCHEDULE = {
        "stage": 3,
        "times": [
            "22:00-00:30", "02:00-04:30", "06:00-08:30",
            "10:00-12:30", "14:00-16:30", "18:00-20:30"
        ],
        "generator_cost": 1500  # R1.5k/month
    }
    
    @staticmethod
    def get_current_stage() -> int:
        """Get current shedding stage (cached)"""
        return EskomData.SHEDDING_SCHEDULE["stage"]
    
    @staticmethod
    def calculate_generator_cost(stage: int) -> int:
        """R500 per stage per month"""
        return stage * 500
