#!/usr/bin/env python3
"""
Gemini API Model Checker
This script checks what Gemini models are available with your API key.
"""

import google.generativeai as genai

# Your API key
GEMINI_API_KEY = "AIzaSyCZzNKMJi4YSo9Q4sUk12_txeCz5M3vQOQ"

def check_gemini_models():
    """Check available Gemini models"""
    print("🔍 Checking available Gemini models...")
    print("=" * 60)
    
    try:
        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        
        # List all available models
        models = genai.list_models()
        
        print("✅ Available models:")
        print("-" * 60)
        
        for model in models:
            print(f"📋 Model: {model.name}")
            print(f"   Display Name: {model.display_name}")
            print(f"   Supported Methods: {model.supported_generation_methods}")
            print()
        
        print("=" * 60)
        print("🎯 Recommended models for generateContent:")
        
        # Filter models that support generateContent
        content_models = [m for m in models if 'generateContent' in m.supported_generation_methods]
        
        if content_models:
            for model in content_models:
                model_name = model.name.split('/')[-1]  # Get just the model name
                print(f"✅ {model_name}")
        else:
            print("❌ No models found that support generateContent")
            
    except Exception as e:
        print(f"❌ Error checking models: {e}")
        print("\n🔧 Possible solutions:")
        print("1. Check your API key is valid")
        print("2. Make sure you have internet connection")
        print("3. Try updating google-generativeai package:")
        print("   pip install --upgrade google-generativeai")

def test_model(model_name):
    """Test a specific model"""
    print(f"\n🧪 Testing model: {model_name}")
    print("-" * 40)
    
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(model_name)
        
        # Simple test
        response = model.generate_content("What is 2+2?")
        print(f"✅ Success! Response: {response.text}")
        return True
        
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

if __name__ == "__main__":
    print("🤖 Gemini API Model Checker")
    print("=" * 60)
    
    # Check available models
    check_gemini_models()
    
    # Test common model names
    print("\n🧪 Testing common model names:")
    print("=" * 60)
    
    test_models = [
        'gemini-pro',
        'gemini-1.0-pro', 
        'gemini-1.5-pro',
        'gemini-1.5-flash'
    ]
    
    working_models = []
    
    for model_name in test_models:
        if test_model(model_name):
            working_models.append(model_name)
    
    print("\n🎉 SUMMARY:")
    print("=" * 60)
    if working_models:
        print("✅ Working models:")
        for model in working_models:
            print(f"   • {model}")
        print(f"\n💡 Use this in your code:")
        print(f"   gemini_model = genai.GenerativeModel('{working_models[0]}')")
    else:
        print("❌ No working models found")
        print("🔧 Check your API key and internet connection")