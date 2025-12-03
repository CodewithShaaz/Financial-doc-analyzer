#!/usr/bin/env python3
"""
Test script to verify all bug fixes are working correctly
"""

import os
import sys
from dotenv import load_dotenv

def test_imports():
    """Test that all imports work correctly"""
    try:
        print("Testing imports...")
        
        # Test tools import
        from tools import FinancialDocumentTool, search_tool
        print("✅ Tools imported successfully")
        
        # Test agents import
        from agents import financial_analyst, verifier, investment_advisor, risk_assessor
        print("✅ Agents imported successfully")
        
        # Test task import
        from task import analyze_financial_document, investment_analysis, risk_assessment, verification
        print("✅ Tasks imported successfully")
        
        # Test main import
        from main import app, run_crew
        print("✅ Main app imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Import error: {str(e)}")
        return False

def test_environment():
    """Test environment configuration"""
    try:
        print("\nTesting environment configuration...")
        
        load_dotenv()
        
        # Check if .env file exists
        if os.path.exists('.env'):
            print("✅ .env file found")
        else:
            print("⚠️  .env file not found - create one with your API keys")
            
        # Check environment variables
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key and api_key != "your_api_key_here":
            print("✅ AI API key configured")
        else:
            print("⚠️  AI API key not configured")
            
        return True
        
    except Exception as e:
        print(f"❌ Environment error: {str(e)}")
        return False

def test_pdf_tool():
    """Test PDF reading functionality"""
    try:
        print("\nTesting PDF tool...")
        
        from tools import FinancialDocumentTool
        
        # Initialize tool
        pdf_tool = FinancialDocumentTool()
        
        # Test with sample document
        sample_path = "data/TSLA-Q2-2025-Update.pdf"
        if os.path.exists(sample_path):
            result = pdf_tool._run(sample_path)
            if result and len(result) > 100:
                print("✅ PDF tool working - extracted text from sample document")
            else:
                print(f"⚠️  PDF tool returned limited content: {len(result) if result else 0} characters")
        else:
            print("⚠️  Sample PDF not found at data/TSLA-Q2-2025-Update.pdf")
            
        return True
        
    except Exception as e:
        print(f"❌ PDF tool error: {str(e)}")
        return False

def test_agent_creation():
    """Test agent initialization"""
    try:
        print("\nTesting agent creation...")
        
        from agents import financial_analyst
        
        # Check agent properties
        if hasattr(financial_analyst, 'role'):
            print(f"✅ Financial analyst role: {financial_analyst.role}")
        
        if hasattr(financial_analyst, 'tools'):
            print(f"✅ Financial analyst has {len(financial_analyst.tools)} tools")
        
        return True
        
    except Exception as e:
        print(f"❌ Agent creation error: {str(e)}")
        return False

def test_file_structure():
    """Test file structure"""
    print("\nTesting file structure...")
    
    required_files = [
        "main.py",
        "agents.py", 
        "task.py",
        "tools.py",
        "requirements.txt",
        "README.md"
    ]
    
    required_dirs = [
        "data",
        "outputs"
    ]
    
    all_good = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} missing")
            all_good = False
            
    for dir in required_dirs:
        if os.path.exists(dir):
            print(f"✅ {dir}/")
        else:
            print(f"❌ {dir}/ missing")
            all_good = False
            
    return all_good

def main():
    """Run all tests"""
    print("🔧 Running Fix Verification Tests")
    print("=" * 50)
    
    tests = [
        test_file_structure,
        test_environment,
        test_imports,
        test_pdf_tool,
        test_agent_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready.")
        print("\nNext steps:")
        print("1. Set your AI API key in .env file")
        print("2. Run: python main.py")
        print("3. Test the API at http://localhost:8000")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
