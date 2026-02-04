"""
🚀 STOKVEL APP - PROFESSIONAL EDITION
Real data, AI integration, beautiful UI
"""
import sys
import os
from pathlib import Path

# FIX IMPORTS
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import customtkinter as ctk
from src.config import Config
from src.core.database import SecureDatabase
from src.ui.app import StokvelApp
from src.utils.sample_data_generator import SampleDataGenerator

def main():
    print("=" * 60)
    print("🌟 Local Finance Hub")
    
    # 🎨 SETUP UI STYLING
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # ✅ SCALING FIXES FOR PROFESSIONAL LOOK
    ctk.set_widget_scaling(0.9)        # 90% widget scale
    ctk.set_window_scaling(1.0)        # 100% window scale
    
    # 🗄️ INITIALIZE DATABASE
    print("\n📊 Initializing database...")
    db = SecureDatabase()
    
    # 👤 CREATE DEFAULT USERS
    print("👤 Setting up user accounts...")
    demo_creds = [
        ("admin", "admin123", "admin"),
        ("thapelo", "secure123", "user"),
        ("fatima", "password456", "user")
    ]
    
    for username, password, role in demo_creds:
        if db.register_user(username, password, role):
            print(f"   ✅ {username} ({role})")
        else:
            print(f"   ⏭️  {username} already exists")
    
    print("\n" + "=" * 60)
    print("🔐 LOGIN CREDENTIALS:")
    print("=" * 60)
    print("Username: admin     | Password: admin123")
    print("Username: thapelo   | Password: secure123")
    print("Username: fatima    | Password: password456")
    print("=" * 60)
    
    # 🤖 VERIFY AI CLIENT
    print("\n🤖 Loading AI modules...")
    try:
        from src.ai.openai_client import OpenAIClient
        ai = OpenAIClient()
        print("   ✅ OpenAI GPT-4o integrated")
    except Exception as e:
        print(f"   ⚠️  AI optional (requires OPENAI_API_KEY)")
    
    # 🎨 LAUNCH APP
    print("\n🚀 Launching application...")
    print("   Theme: Dark Mode | Window: 1280x720 (Responsive)")
    print("   All features ready: Dashboard, Spaza, Stokvel, Credit, Reports")
    print("\n" + "=" * 60)
    
    # CREATE AND RUN APP
    app = StokvelApp(db)
    app.run()

if __name__ == "__main__":
    main()

