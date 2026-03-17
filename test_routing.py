#!/usr/bin/env python3
"""
Router Test Script
Tests the routing logic to see which tool gets selected for different inputs.
"""

def test_enhanced_router(user_input):
    """Test the routing logic"""
    text = user_input.lower()
    
    # Math detection
    if any(symbol in text for symbol in ["+", "-", "*", "/", "**", "=", "calculate"]):
        return "calculator", "Math symbols detected"
    
    # Enhanced Search detection
    elif any(keyword in text for keyword in [
        "search", "find", "lookup", "google", "what is", "who is", "when is", "when did", 
        "where is", "how to", "how do", "why is", "why did", "tell me about",
        "latest", "news", "current", "today", "recent", "weather", "temperature",
        "price of", "cost of", "information about", "details about", "facts about",
        "wikipedia", "definition of", "meaning of", "explain what is", "what are",
        "current events", "breaking news", "stock price", "exchange rate",
        "time in", "population of", "capital of", "president of", "ceo of"
    ]):
        return "search", "Search keywords detected"
    
    # AI chat detection (everything else)
    else:
        return "ai_chat", "General conversation/question"

def main():
    """Test various inputs"""
    print("🧪 ROUTER TESTING")
    print("=" * 60)
    
    test_cases = [
        # Should route to SEARCH
        "what is the weather today",
        "latest news about AI",
        "who is the president",
        "current events",
        "search for Python tutorials",
        "find information about quantum physics",
        "tell me about machine learning",
        "what are the latest developments",
        "how to learn programming",
        "price of Bitcoin",
        "population of Japan",
        
        # Should route to CALCULATOR
        "5+5",
        "calculate 10*3",
        "what is 15/3",
        "100-50",
        
        # Should route to AI CHAT
        "explain quantum physics",
        "write a poem",
        "tell me a joke",
        "help me understand recursion",
        "create a story about robots"
    ]
    
    print("🔍 SEARCH ROUTING TESTS:")
    print("-" * 60)
    for test in test_cases[:11]:  # First 11 are search tests
        route, reason = test_enhanced_router(test)
        status = "✅" if route == "search" else "❌"
        print(f"{status} '{test}' → {route} ({reason})")
    
    print("\n🧮 CALCULATOR ROUTING TESTS:")
    print("-" * 60)
    for test in test_cases[11:15]:  # Next 4 are calculator tests
        route, reason = test_enhanced_router(test)
        status = "✅" if route == "calculator" else "❌"
        print(f"{status} '{test}' → {route} ({reason})")
    
    print("\n🤖 AI CHAT ROUTING TESTS:")
    print("-" * 60)
    for test in test_cases[15:]:  # Last 5 are AI chat tests
        route, reason = test_enhanced_router(test)
        status = "✅" if route == "ai_chat" else "❌"
        print(f"{status} '{test}' → {route} ({reason})")
    
    print("\n🎯 SUMMARY:")
    print("=" * 60)
    
    # Count results
    search_correct = sum(1 for test in test_cases[:11] if test_enhanced_router(test)[0] == "search")
    calc_correct = sum(1 for test in test_cases[11:15] if test_enhanced_router(test)[0] == "calculator")
    ai_correct = sum(1 for test in test_cases[15:] if test_enhanced_router(test)[0] == "ai_chat")
    
    print(f"Search routing: {search_correct}/11 correct")
    print(f"Calculator routing: {calc_correct}/4 correct")
    print(f"AI chat routing: {ai_correct}/5 correct")
    
    total_correct = search_correct + calc_correct + ai_correct
    total_tests = len(test_cases)
    
    print(f"\nOverall: {total_correct}/{total_tests} ({total_correct/total_tests*100:.1f}%) correct")
    
    if total_correct == total_tests:
        print("🎉 All routing tests passed! Your router should work correctly.")
    else:
        print("⚠️  Some routing issues detected. Check the keywords in enhanced_router.")
    
    print("\n💡 To test in your chatbot, try:")
    print("   'what is the weather today' (should use search)")
    print("   '5+5' (should use calculator)")
    print("   'explain AI' (should use AI chat)")

if __name__ == "__main__":
    main()