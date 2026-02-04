"""
🌱 SAMPLE DATA GENERATOR
Create realistic test data for development & demo
"""
import random
from datetime import datetime, timedelta
from src.core.database import SecureDatabase

class SampleDataGenerator:
    """GENERATE REALISTIC SAMPLE DATA"""
    
    SPAZA_NAMES = [
        "Mama Cynthia's Corner Store", "Thapelo's Quick Shop", "Khumalo's Daily Mart",
        "Queen Street Supplies", "Sunrise Spaza", "Township Express", "Blessing Depot"
    ]
    
    STOKVEL_NAMES = [
        "Soweto Savings Club", "Dlamini's Fund", "Youth Hope Initiative",
        "Community Development Pool", "Women Entrepreneurs Fund", "Future Leaders Circle"
    ]
    
    @staticmethod
    def generate_spaza_sales(user_id: int, days: int = 30) -> list:
        """Generate random spaza daily sales"""
        sales = []
        for i in range(days):
            date = (datetime.now() - timedelta(days=days-i-1)).date()
            daily_sales = round(random.uniform(1500, 4500), 2)
            expenses = round(daily_sales * random.uniform(0.3, 0.45), 2)
            stage = random.randint(0, 4)  # Load shedding stage
            
            sales.append({
                "user_id": user_id,
                "date": date.isoformat(),
                "sales": daily_sales,
                "expenses": expenses,
                "stage": stage,
                "profit": daily_sales - expenses - (stage * 350)
            })
        return sales
    
    @staticmethod
    def generate_stokvel_contributions(user_id: int, num_groups: int = 3) -> list:
        """Generate stokvel group memberships"""
        contributions = []
        for i in range(num_groups):
            contributions.append({
                "user_id": user_id,
                "group_name": random.choice(SampleDataGenerator.STOKVEL_NAMES),
                "amount": random.choice([250, 350, 500, 1000]),
                "frequency": random.choice(["Weekly", "Bi-weekly", "Monthly"]),
                "members": random.randint(8, 20),
                "reliability": random.uniform(85, 98),
                "joined_date": (datetime.now() - timedelta(days=random.randint(30, 365))).date().isoformat()
            })
        return contributions
    
    @staticmethod
    def generate_user_profile(username: str) -> dict:
        """Generate complete user profile"""
        return {
            "username": username,
            "role": "user",
            "monthly_income": round(random.uniform(15000, 35000), 2),
            "credit_score": random.randint(650, 800),
            "stokvel_reliability": round(random.uniform(80, 98), 1),
            "payment_history": round(random.uniform(85, 100), 1),
            "debt_to_income": round(random.uniform(20, 50), 1),
            "created_date": (datetime.now() - timedelta(days=random.randint(30, 365))).date().isoformat()
        }
    
    @staticmethod
    def populate_database(db: SecureDatabase, num_users: int = 3):
        """POPULATE DATABASE WITH SAMPLE DATA"""
        # CREATE SAMPLE USERS
        demo_users = [
            ("admin", "admin123", "admin"),
            ("thapelo", "secure123", "user"),
            ("fatima", "password456", "user")
        ]
        
        created_users = []
        for username, password, role in demo_users:
            if db.register_user(username, password, role):
                print(f"✅ Created user: {username}")
                # Get user ID (would need to query DB)
                created_users.append({"username": username, "id": len(created_users) + 1})
        
        print(f"\n🌱 Generated {len(created_users)} sample users")
        return created_users
    
    @staticmethod
    def get_demo_spaza_data() -> dict:
        """GET DEMO SPAZA DATA FOR DASHBOARD"""
        return {
            "shop_name": random.choice(SampleDataGenerator.SPAZA_NAMES),
            "monthly_sales": round(random.uniform(45000, 85000), 2),
            "monthly_expenses": round(random.uniform(20000, 40000), 2),
            "average_daily_sales": round(random.uniform(1500, 3500), 2),
            "profit_margin": round(random.uniform(35, 55), 1),
            "total_customers": random.randint(150, 500),
            "top_categories": ["Snacks (25%)", "Beverages (20%)", "Toiletries (18%)"],
            "growth_rate": round(random.uniform(-5, 15), 1)
        }
    
    @staticmethod
    def get_demo_credit_data() -> dict:
        """GET DEMO CREDIT DATA FOR DASHBOARD"""
        return {
            "score": random.randint(700, 800),
            "status": "Excellent",
            "payment_history": round(random.uniform(90, 100), 0),
            "stokvel_reliability": round(random.uniform(85, 98), 0),
            "debt_to_income": round(random.uniform(25, 45), 0),
            "bond_qualification": "R500,000",
            "loan_qualification": "R50,000",
            "last_updated": datetime.now().strftime("%Y-%m-%d")
        }
    
    @staticmethod
    def get_demo_stokvel_data() -> dict:
        """GET DEMO STOKVEL DATA FOR DASHBOARD"""
        return {
            "groups_joined": random.randint(2, 5),
            "total_contributed": round(random.uniform(2000, 10000), 2),
            "average_contribution": round(random.uniform(300, 800), 2),
            "reliability_score": round(random.uniform(90, 99), 1),
            "on_time_payment_rate": round(random.uniform(95, 100), 0),
            "estimated_payout": round(random.uniform(5000, 25000), 2),
            "next_payout_date": (datetime.now() + timedelta(days=random.randint(10, 90))).strftime("%Y-%m-%d")
        }

# USAGE EXAMPLE
if __name__ == "__main__":
    db = SecureDatabase()
    print("📊 Sample Data Generator")
    print("=" * 40)
    
    # POPULATE DATABASE
    users = SampleDataGenerator.populate_database(db)
    
    # SHOW SAMPLE DATA
    print("\n📱 Sample Dashboard Data:")
    print("Spaza:", SampleDataGenerator.get_demo_spaza_data())
    print("\n💳 Credit:", SampleDataGenerator.get_demo_credit_data())
    print("\n👥 Stokvel:", SampleDataGenerator.get_demo_stokvel_data())
    
    print("\n✅ Sample data generation complete!")
