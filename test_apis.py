#!/usr/bin/env python3
"""
API Test Script
Tests both Gemini AI and Tavily Search APIs to make sure they're working.
"""

import google.generativeai as genai
from tavily import TavilyClient

# API Keys
GEMINI_API_KEY = "AIzaSyCZzNKMJi4YSo9Q4sUk12_txeCz5M3vQOQ"
TAVILY_API_KEY = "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"

def test_gemini():
    """Test Gemini AI"""
    print("🤖 Testing Gemini AI...")
    print("-" * 50)
    
    try:
        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Try different models
        models_to_test = ['gemini-3-flash-preview', 'gemini-1.0-pro', 'gemini-pro', 'gemini-1.5-pro']
        
        for model_name in models_to_test:
            try:
                print(f"Testing model: {model_name}")
                model = genai.GenerativeModel(model_name)
                
                # Simple test
                response = model.generate_content("What is 2+2? Answer briefly.")
                print(f"✅ SUCCESS with {model_name}")
                print(f"Response: {response.text}")
                return model_name
                
            except Exception as e:
                print(f"❌ Failed {model_name}: {e}")
                continue
        
        print("❌ All Gemini models failed")
        return None
        
    except Exception as e:
        print(f"❌ Gemini setup error: {e}")
        return None

def test_tavily():
    """Test Tavily Search"""
    print("\n🌐 Testing Tavily Search...")
    print("-" * 50)
    
    try:
        # Configure Tavily
        client = TavilyClient(api_key=TAVILY_API_KEY)
        
        # Simple search test
        print("Searching for: 'Python programming'")
        results = client.search(
            query="Python programming",
            search_depth="basic",
            max_results=2
        )
        
        if results and 'results' in results:
            print(f"✅ SUCCESS! Found {len(results['results'])} results")
            
            for i, result in enumerate(results['results'][:2], 1):
                title = result.get('title', 'No title')[:50]
                url = result.get('url', 'No URL')
                print(f"{i}. {title}...")
                print(f"   URL: {url}")
            
            return True
        else:
            print("❌ No results returned")
            return False
            
    except Exception as e:
        print(f"❌ Tavily error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 API TEST SUITE")
    print("=" * 60)
    
    # Test Gemini
    working_gemini_model = test_gemini()
    
    # Test Tavily
    tavily_working = test_tavily()
    
    # Summary
    print("\n🎯 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    if working_gemini_model:
        print(f"✅ Gemini AI: Working with model '{working_gemini_model}'")
    else:
        print("❌ Gemini AI: Not working")
    
    if tavily_working:
        print("✅ Tavily Search: Working perfectly")
    else:
        print("❌ Tavily Search: Not working")
    
    # Recommendations
    print("\n💡 RECOMMENDATIONS:")
    print("-" * 60)
    
    if working_gemini_model and tavily_working:
        print("🎉 Both APIs working! Your Phase 4 chatbot is fully functional!")
        print(f"📝 Make sure main3.py uses: gemini_model = genai.GenerativeModel('{working_gemini_model}')")
        
    elif working_gemini_model and not tavily_working:
        print("🤖 Gemini AI works, but Tavily search needs fixing")
        print("🔧 Check your Tavily API key or internet connection")
        
    elif not working_gemini_model and tavily_working:
        print("🌐 Tavily search works, but Gemini AI needs fixing")
        print("🔧 Try different Gemini model names or check API key")
        
    else:
        print("❌ Both APIs need fixing")
        print("🔧 Check internet connection and API keys")
    
    print("\n🚀 Next step: Run 'python main3.py' to test your chatbot!")

if __name__ == "__main__":
    main()