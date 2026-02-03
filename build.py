"""
🔨 PRODUCTION EXE BUILDER - 60MB SINGLE FILE
Deploy anywhere - township spaza PCs ready
"""
import PyInstaller.__main__
import os
from pathlib import Path

def build_production_exe():
    """CREATE SINGLE EXECUTABLE FOR WINDOWS"""
    PyInstaller.__main__.run([
        'src/main.py',
        '--name=StokvelHub',
        '--icon=assets/stokvel_logo.ico',
        '--windowed',           # No console
        '--onefile',            # Single 60MB EXE
        '--add-data=assets;assets',
        '--hidden-import=customtkinter',
        '--hidden-import=reportlab',
        '--hidden-import=cryptography',
        '--collect-all=customtkinter',
        '--distpath=dist/',
        '--workpath=build/'
    ])
    print("✅ PRODUCTION EXE: dist/StokvelHub.exe")
    print("📦 Ready for township deployment!")

if __name__ == "__main__":
    build_production_exe()
