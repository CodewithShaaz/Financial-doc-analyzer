#!/usr/bin/env python3
"""
Setup script to install dependencies and verify the environment
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and return success status"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully")
            return True
        else:
            print(f"❌ {description} failed:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ {description} failed with exception: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("🚀 Financial Document Analyzer Setup")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    print("✅ Python version compatible")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing requirements"):
        print("\n⚠️  If installation failed, try:")
        print("pip install --upgrade pip")
        print("pip install -r requirements.txt --no-cache-dir")
        return False
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("\n⚠️  .env file not found. Creating template...")
        env_template = """# API Keys - Replace with your actual keys
GOOGLE_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here

# LLM Configuration
LLM_MODEL=gemini-pro
LLM_TEMPERATURE=0.1"""
        
        with open('.env', 'w') as f:
            f.write(env_template)
        print("✅ .env template created")
        print("📝 Please edit .env file and add your AI API keys")
    
    # Create directories if they don't exist
    os.makedirs('outputs', exist_ok=True)
    print("✅ Output directory ready")
    
    # Check sample document
    if os.path.exists('data/TSLA-Q2-2025-Update.pdf'):
        print("✅ Sample document available")
    else:
        print("⚠️  Sample document not found - you can still upload your own PDFs")
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Edit .env file with your AI API key")
    print("2. Run: python test_fixes.py (to verify system)")
    print("3. Run: python main.py (to start the API)")
    print("4. Visit: http://localhost:8000/health")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
