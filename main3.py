# 📦 STEP 1: Import the tools we need
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
import json
import google.generativeai as genai
from tavily import TavilyClient
import os

# 🔑 STEP 2: Setup API Keys
GEMINI_API_KEY = "AIzaSyCZzNKMJi4YSo9Q4sUk12_txeCz5M3vQOQ"
TAVILY_API_KEY = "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"

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
gemini_model = genai.GenerativeModel('gemini-3-flash-preview')

# Configure Tavily (you'll need to sign up at tavily.com for free API key)
try:
    tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
    tavily_available = True
except:
    tavily_available = False
    print("⚠️  Tavily API key not set. Using mock search.")

# 🎒 STEP 3: Create the Enhanced State
class AgentState(TypedDict):
    user_input: str      # What the user types
    tool: str            # Which tool to use
    result: str          # The answer we get
    approved: bool       # Did the human approve the action?
    history: list        # Track all steps taken
    llm_response: str    # NEW! Response from Gemini
    search_results: list # NEW! Results from Tavily
# 🤖 STEP 4: Create the Gemini LLM Tool
def gemini_tool(state):
    """This tool uses Gemini AI to answer questions intelligently"""
    query = state["user_input"]
    
    try:
        print(f"🤖 Gemini AI is thinking about: {query}")
        
        # Create a smart prompt for Gemini
        prompt = f"""
        You are a helpful AI assistant. Answer this question clearly and concisely:
        
        Question: {query}
        
        Please provide a helpful, accurate, and friendly response.
        """
        
        # Get response from Gemini
        response = gemini_model.generate_content(prompt)
        result = response.text
        
        print(f"✅ Gemini AI responded!")
        
    except Exception as e:
        result = f"Sorry, I couldn't process that with Gemini AI. Error: {str(e)}"
        print(f"❌ Gemini AI error: {e}")
    
    # Add to history
    history = state.get("history", [])
    history.append({
        "step": "gemini_ai", 
        "query": query,
        "result": result[:100] + "..." if len(result) > 100 else result
    })
    
    return {"result": result, "llm_response": result, "history": history}

# 🔍 STEP 5: Create the Real Tavily Search Tool
def tavily_search_tool(state):
    """This tool searches the real internet using Tavily"""
    query = state["user_input"]
    
    print(f"🌐 TAVILY SEARCH ACTIVATED!")
    print(f"🔍 Query: '{query}'")
    print(f"🔑 API Available: {tavily_available}")
    
    try:
        if tavily_available:
            print(f"🌐 Searching the internet for: {query}")
            
            # Search with Tavily
            search_results = tavily_client.search(
                query=query,
                search_depth="basic",
                max_results=3
            )
            
            print(f"� Raw results received: {len(search_results.get('results', []))} items")
            
            # Format the results
            if search_results and 'results' in search_results:
                formatted_results = []
                result_text = f"🔍 Found {len(search_results['results'])} results for '{query}':\n\n"
                
                for i, result in enumerate(search_results['results'][:3], 1):
                    title = result.get('title', 'No title')
                    content = result.get('content', 'No content')
                    url = result.get('url', 'No URL')
                    
                    result_text += f"{i}. **{title}**\n"
                    result_text += f"   {content[:200]}...\n"
                    result_text += f"   Source: {url}\n\n"
                    
                    formatted_results.append({
                        'title': title,
                        'content': content[:200],
                        'url': url
                    })
                
                print(f"✅ Successfully formatted {len(formatted_results)} search results!")
                
            else:
                result_text = f"🔍 No results found for '{query}'"
                formatted_results = []
                print("❌ No results in API response")
        
        else:
            # Fallback when Tavily is not available
            result_text = f"🔍 Mock search result for: {query}\n\n"
            result_text += "This is a simulated search result. To get real results:\n"
            result_text += "1. Sign up at tavily.com for a free API key\n"
            result_text += "2. Replace TAVILY_API_KEY in the code\n"
            result_text += "3. Restart the chatbot"
            formatted_results = []
            print(f"🔍 Mock search executed (Tavily not configured)")
    
    except Exception as e:
        result_text = f"Sorry, search failed. Error: {str(e)}"
        formatted_results = []
        print(f"❌ Search error: {e}")
    
    # Add to history
    history = state.get("history", [])
    history.append({
        "step": "web_search", 
        "query": query,
        "results_count": len(formatted_results),
        "tavily_available": tavily_available
    })
    
    return {
        "result": result_text, 
        "search_results": formatted_results, 
        "history": history
    }

# 🧮 STEP 6: Enhanced Calculator Tool
def calculator_tool(state):
    """Enhanced calculator with better error handling"""
    expression = state["user_input"]
    try:
        # Safety check - only allow basic math operations
        allowed_chars = set('0123456789+-*/.() ')
        if not all(c in allowed_chars for c in expression):
            result = "❌ Invalid characters in math expression. Only numbers and +, -, *, /, (, ) allowed."
        else:
            result = str(eval(expression))
            print(f"🧮 Calculator solved: {expression} = {result}")
    except ZeroDivisionError:
        result = "❌ Error: Cannot divide by zero!"
    except:
        result = "❌ Invalid math expression. Please check your syntax."
    
    # Add to history
    history = state.get("history", [])
    history.append({
        "step": "calculator", 
        "expression": expression,
        "result": result
    })
    
    return {"result": result, "history": history}
# 🧠 STEP 7: Enhanced Router with AI Detection
def enhanced_router(state):
    """Smart router that decides between calculator, search, or AI chat"""
    text = state["user_input"].lower()
    
    # Add to history
    history = state.get("history", [])
    
    # Math detection
    if any(symbol in text for symbol in ["+", "-", "*", "/", "**", "=", "calculate"]):
        print("🤔 Router: Math detected → Calculator (needs approval)")
        history.append({
            "step": "router", 
            "decision": "calculator", 
            "reason": "Math symbols detected"
        })
        return "approval"
    
    # Enhanced Search detection - more comprehensive keywords
    elif any(keyword in text for keyword in [
        "search", "find", "lookup", "google", "what is", "who is", "when is", "when did", 
        "where is", "how to", "how do", "why is", "why did", "tell me about",
        "latest", "news", "current", "today", "recent", "weather", "temperature",
        "price of", "cost of", "information about", "details about", "facts about",
        "wikipedia", "definition of", "meaning of", "explain what is", "what are",
        "current events", "breaking news", "stock price", "exchange rate",
        "time in", "population of", "capital of", "president of", "ceo of"
    ]):
        print("🤔 Router: Search query detected → Web Search")
        print(f"🔍 Detected keywords in: '{state['user_input']}'")
        history.append({
            "step": "router", 
            "decision": "search", 
            "reason": "Search keywords detected"
        })
        return "search"
    
    # AI chat detection (everything else)
    else:
        print("🤔 Router: General question → Gemini AI")
        print(f"🤖 No search keywords found in: '{state['user_input']}'")
        history.append({
            "step": "router", 
            "decision": "ai_chat", 
            "reason": "General conversation/question"
        })
        return "ai_chat"

# 🚦 STEP 8: Enhanced Approval Step
def approval_step(state):
    """Enhanced approval with more options"""
    print("\n" + "="*70)
    print("⚠️  HUMAN APPROVAL REQUIRED - BREAKPOINT!")
    print("="*70)
    print(f"📋 Action: Run calculator on '{state['user_input']}'")
    
    # Show current state
    print("\n🔍 CURRENT STATE:")
    print("-" * 70)
    print(f"  user_input: {state['user_input']}")
    print(f"  tool: {state.get('tool', 'Not set')}")
    print(f"  approved: {state.get('approved', False)}")
    print(f"  history steps: {len(state.get('history', []))}")
    print("-" * 70)
    
    # Enhanced options
    print("\n🎮 OPTIONS:")
    print("  1. 'yes' - Approve calculation")
    print("  2. 'no' - Reject calculation") 
    print("  3. 'inspect' - View full state")
    print("  4. 'history' - View execution history")
    print("  5. 'edit' - Edit input (Time Travel)")
    print("  6. 'switch-ai' - Use Gemini AI instead")
    print("  7. 'switch-search' - Use web search instead")
    print("="*70)
    
    while True:
        choice = input("\n🤔 Your choice: ").lower().strip()
        
        if choice in ["yes", "y"]:
            print("✅ Approved! Proceeding with calculation...\n")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "approved", "by": "human"})
            return {"approved": True, "history": history}
        
        elif choice in ["no", "n"]:
            print("❌ Rejected! Action cancelled.\n")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "rejected", "by": "human"})
            return {"approved": False, "result": "Action cancelled by human", "history": history}
        
        elif choice == "inspect":
            print("\n" + "="*70)
            print("🔍 FULL STATE INSPECTION:")
            print("="*70)
            print(json.dumps(dict(state), indent=2, default=str))
            print("="*70)
        
        elif choice == "history":
            print("\n" + "="*70)
            print("📜 EXECUTION HISTORY:")
            print("="*70)
            history = state.get("history", [])
            if history:
                for i, step in enumerate(history, 1):
                    print(f"\n{i}. {step.get('step', 'Unknown').upper()}")
                    for key, value in step.items():
                        if key != 'step':
                            print(f"   {key}: {value}")
            else:
                print("No history yet.")
            print("="*70)
        
        elif choice == "edit":
            print("\n" + "="*70)
            print("✏️  TIME TRAVEL: EDIT INPUT")
            print("="*70)
            print(f"Current input: {state['user_input']}")
            new_input = input("Enter new input: ").strip()
            
            if new_input:
                print(f"✅ Input changed to '{new_input}'")
                history = state.get("history", [])
                history.append({
                    "step": "time_travel", 
                    "action": "edited_input", 
                    "old": state['user_input'], 
                    "new": new_input
                })
                return {
                    "user_input": new_input, 
                    "approved": False, 
                    "history": history, 
                    "result": "Input edited via time travel"
                }
        
        elif choice == "switch-ai":
            print("🔄 Switching to Gemini AI...")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "switch_to_ai", "by": "human"})
            return {"approved": False, "result": "Switched to AI", "history": history, "switch_to": "ai"}
        
        elif choice == "switch-search":
            print("🔄 Switching to web search...")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "switch_to_search", "by": "human"})
            return {"approved": False, "result": "Switched to search", "history": history, "switch_to": "search"}
        
        else:
            print("❌ Invalid choice. Try: yes, no, inspect, history, edit, switch-ai, switch-search")

# 🧠 STEP 9: Enhanced Approval Router
def approval_router(state):
    """Enhanced router after approval"""
    if state.get("approved", False):
        return "calculator"
    elif state.get("switch_to") == "ai":
        return "ai_chat"
    elif state.get("switch_to") == "search":
        return "search"
    elif state.get("result") == "Input edited via time travel":
        return "restart"
    else:
        return "end"

# 🔄 STEP 10: Restart Node
def restart_node(state):
    """Restart with edited input"""
    print("🔄 Restarting with new input...")
    return {"result": "", "approved": False, "switch_to": None}
# 🗺️ STEP 11: Build the Enhanced Graph
print("🏗️ Building enhanced chatbot with Gemini AI and Tavily Search...")

# Create memory saver for checkpoints
memory = MemorySaver()

# Create the graph
graph = StateGraph(AgentState)

# Add all the nodes
graph.add_node("calculator", calculator_tool)
graph.add_node("search", tavily_search_tool)
graph.add_node("ai_chat", gemini_tool)
graph.add_node("approval", approval_step)
graph.add_node("restart", restart_node)

# Main router
graph.add_conditional_edges(
    "__start__",
    enhanced_router,
    {
        "approval": "approval",      # Math needs approval
        "search": "search",          # Search is direct
        "ai_chat": "ai_chat"         # AI chat is direct
    }
)

# After approval
graph.add_conditional_edges(
    "approval",
    approval_router,
    {
        "calculator": "calculator",
        "ai_chat": "ai_chat",
        "search": "search", 
        "restart": "restart",
        "end": END
    }
)

# After restart, go back to router
graph.add_conditional_edges(
    "restart",
    enhanced_router,
    {
        "approval": "approval",
        "search": "search",
        "ai_chat": "ai_chat"
    }
)

# Set end points
graph.add_edge("calculator", END)
graph.add_edge("search", END)
graph.add_edge("ai_chat", END)

# Compile with checkpointer
app = graph.compile(checkpointer=memory)

print("✅ Enhanced chatbot ready!\n")

# ▶️ STEP 12: Run the Enhanced Chatbot
print("=" * 80)
print("🤖 ENHANCED CHATBOT - Phase 4: GEMINI AI + REAL WEB SEARCH")
print("=" * 80)
print("🌟 New Features:")
print("  • 🤖 Gemini AI for intelligent conversations")
print("  • 🌐 Real web search with Tavily")
print("  • 🧮 Enhanced calculator with safety checks")
print("  • 🎮 Smart routing based on input type")
print("  • ⏸️ Advanced breakpoints with switching options")
print()
print("🎯 Try these examples:")
print("  • Math: '5+5' or 'calculate 10*3'")
print("  • Search: 'what is the weather today' or 'latest news'")
print("  • AI Chat: 'explain quantum physics' or 'tell me a joke'")
print("  • Commands: 'show history', 'help', 'quit'")
print("=" * 80)
print()

# Show API status
print("🔑 API Status:")
print(f"  • Gemini AI: ✅ Configured")
print(f"  • Tavily Search: {'✅ Available' if tavily_available else '❌ Need API key'}")
if not tavily_available:
    print("    → Sign up at tavily.com for free API key")
    print("    → Replace TAVILY_API_KEY in the code")
print("=" * 80)
print()

# Store last result for history viewing
last_result = None
session_id = 1

while True:
    message = input("You: ")
    
    if message.lower() in ['quit', 'exit', 'bye']:
        print("👋 Goodbye!")
        break
    
    # Special commands
    if message.lower() == 'show history':
        if last_result and last_result.get('history'):
            print("\n" + "="*80)
            print("📜 EXECUTION HISTORY (Last Query):")
            print("="*80)
            for i, step in enumerate(last_result['history'], 1):
                print(f"\n{i}. {step.get('step', 'Unknown').upper()}")
                for key, value in step.items():
                    if key != 'step':
                        print(f"   {key}: {value}")
            print("="*80)
        else:
            print("❌ No history available. Run a query first!")
        print()
        continue
    
    if message.lower() == 'help':
        print("\n" + "="*80)
        print("🆘 AVAILABLE COMMANDS:")
        print("="*80)
        print("Main Commands:")
        print("  show history  - View execution history")
        print("  help          - Show this help")
        print("  quit          - Exit chatbot")
        print()
        print("Input Types:")
        print("  Math: '5+5', 'calculate 10*3'")
        print("  Search: 'what is...', 'latest news', 'weather'")
        print("  AI Chat: 'explain...', 'tell me about...'")
        print()
        print("At Breakpoints:")
        print("  yes/no        - Approve/reject")
        print("  inspect       - View full state")
        print("  history       - View steps")
        print("  edit          - Time travel")
        print("  switch-ai     - Use AI instead")
        print("  switch-search - Use search instead")
        print("="*80)
        print()
        continue
    
    # Run the chatbot
    config = {"configurable": {"thread_id": str(session_id)}}
    
    try:
        result = app.invoke({
            "user_input": message,
            "approved": False,
            "history": [],
            "llm_response": "",
            "search_results": []
        }, config)
        
        last_result = result
        
        # Print result
        print(f"\n🤖 Bot: {result['result']}")
        
        # Show additional info
        if result.get('history'):
            print(f"\n📊 Steps taken: {len(result['history'])}")
            print("💡 Type 'show history' for details")
        
        print("\n" + "-" * 80)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please try again or type 'help' for assistance.")
        print("\n" + "-" * 80)
    
    session_id += 1