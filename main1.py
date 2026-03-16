# 📦 STEP 1: Import the tools we need
from typing import TypedDict
from langgraph.graph import StateGraph, END

# 🎒 STEP 2: Create the State (The Backpack)
# This is like a backpack that carries information through the chatbot
# NOW WITH APPROVAL TRACKING!
class AgentState(TypedDict):
    user_input: str      # What the user types
    tool: str            # Which tool to use (calculator or search)
    result: str          # The answer we get
    approved: bool       # NEW! Did the human approve the action?

# 🔧 STEP 3: Create the Calculator Tool
# This is like a calculator gadget your robot can use
def calculator_tool(state):
    """This tool does math calculations"""
    expression = state["user_input"]
    try:
        # eval() calculates math expressions like "5+5"
        result = str(eval(expression))
        print(f"✅ Calculator executed: {expression} = {result}")
    except:
        result = "Invalid math expression"
    
    return {"result": result}

# 🔍 STEP 4: Create the Search Tool
# This is like a search gadget (for now it's fake, just for learning)
def search_tool(state):
    """This tool searches for information"""
    query = state["user_input"]
    result = f"🔍 Searching internet for: {query}"
    print(f"✅ Search tool executed!")
    
    return {"result": result}

# 🧠 STEP 5: Create the Router (The Brain)
# This decides which tool to use based on what the user types
def router(state):
    """This is the brain that decides: calculator or search?"""
    text = state["user_input"]
    
    # If the text has math symbols, use calculator (which needs approval)
    if any(symbol in text for symbol in ["+", "-", "*", "/", "**"]):
        print("🤔 Router thinking... I see math symbols! Needs approval first.")
        return "approval"  # Go to approval step first!
    else:
        print("🤔 Router thinking... No math symbols. Using search (no approval needed).")
        return "search"

# 🚦 STEP 7: NEW! Add Approval Node (Human-in-the-Loop)
# This is where the bot asks YOU for permission!
def approval_step(state):
    """This is where the human decides: yes or no?"""
    print("\n" + "="*50)
    print("⚠️  HUMAN APPROVAL REQUIRED!")
    print("="*50)
    print(f"📋 Action: Run calculator on '{state['user_input']}'")
    print("="*50)
    
    # Ask the human for approval
    approve = input("🤔 Do you approve this action? (yes/no): ").lower()
    
    if approve in ["yes", "y"]:
        print("✅ Approved! Proceeding with calculation...\n")
        return {"approved": True}
    else:
        print("❌ Rejected! Action cancelled.\n")
        return {"approved": False, "result": "Action cancelled by human"}

# 🧠 STEP 8: Decision After Approval
# This decides what to do after the human approves or rejects
def approval_router(state):
    """After approval, decide: execute or end?"""
    if state.get("approved", False):
        print("➡️  Approval granted. Going to calculator...")
        return "calculator"
    else:
        print("➡️  Approval denied. Ending...")
        return "end"

# 🗺️ STEP 9: Build the Graph (The Road Map) - NOW WITH APPROVAL!
# This connects everything together like a map
print("🏗️ Building the chatbot graph with Human-in-the-Loop...")

# Create a new graph with our state
graph = StateGraph(AgentState)

# Add the tools as "nodes" (like stops on a map)
graph.add_node("calculator", calculator_tool)
graph.add_node("search", search_tool)
graph.add_node("approval", approval_step)  # NEW! Approval node

# Add the router that decides which path to take
graph.add_conditional_edges(
    "__start__",  # Start here
    router,       # Use the router to decide
    {
        "approval": "approval",  # Calculator needs approval first
        "search": "search"       # Search doesn't need approval
    }
)

# NEW! After approval, decide what to do
graph.add_conditional_edges(
    "approval",
    approval_router,
    {
        "calculator": "calculator",  # If approved, go to calculator
        "end": END                   # If rejected, end
    }
)

# Set end points
graph.add_edge("calculator", END)
graph.add_edge("search", END)

# Compile the graph (make it ready to use)
app = graph.compile()

print("✅ Chatbot with Human-in-the-Loop is ready!\n")

# ▶️ STEP 10: Run the Chatbot
# This is the main loop where you can chat with the bot
print("=" * 60)
print("🤖 ROUTER CHATBOT - Phase 2: HUMAN-IN-THE-LOOP")
print("=" * 60)
print("📚 How it works:")
print("  • Math calculations need YOUR APPROVAL first")
print("  • Search queries run automatically (no approval needed)")
print()
print("🎯 Try these examples:")
print("  • Type: 5+5          (will ask for approval)")
print("  • Type: 10*3         (will ask for approval)")
print("  • Type: What is AI   (runs automatically)")
print("  • Type: quit         (to exit)")
print("=" * 60)
print()

# 🎮 The Flow Diagram:
print("📊 FLOW DIAGRAM:")
print("""
    User Message
         │
         ▼
      Router
      /     \\
  Math?    Search
     │        │
     ▼        ▼
  Approval  Execute
     │
  Yes/No?
     │
     ▼
  Execute
""")
print("=" * 60)
print()

while True:
    # Get input from user
    message = input("You: ")
    
    # Exit if user types 'quit'
    if message.lower() in ['quit', 'exit', 'bye']:
        print("👋 Goodbye!")
        break
    
    # Run the chatbot with the user's message
    result = app.invoke({
        "user_input": message,
        "approved": False  # Start with not approved
    })
    
    # Print the result
    print(f"🤖 Bot: {result['result']}\n")
    print("-" * 60)
