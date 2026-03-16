# 📦 STEP 1: Import the tools we need
from typing import TypedDict
from langgraph.graph import StateGraph, END

# 🎒 STEP 2: Create the State (The Backpack)
# This is like a backpack that carries information through the chatbot
class AgentState(TypedDict):
    user_input: str      # What the user types
    tool: str            # Which tool to use (calculator or search)
    result: str          # The answer we get

# 🔧 STEP 3: Create the Calculator Tool
# This is like a calculator gadget your robot can use
def calculator_tool(state):
    """This tool does math calculations"""
    expression = state["user_input"]
    try:
        # eval() calculates math expressions like "5+5"
        result = str(eval(expression))
        print(f"🧮 Calculator is solving: {expression}")
    except:
        result = "Invalid math expression"
    
    return {"result": result}

# 🔍 STEP 4: Create the Search Tool
# This is like a search gadget (for now it's fake, just for learning)
def search_tool(state):
    """This tool searches for information"""
    query = state["user_input"]
    result = f"🔍 Searching internet for: {query}"
    print(f"🌐 Search tool activated!")
    
    return {"result": result}

# 🧠 STEP 5: Create the Router (The Brain)
# This decides which tool to use based on what the user types
def router(state):
    """This is the brain that decides: calculator or search?"""
    text = state["user_input"]
    
    # If the text has math symbols, use calculator
    if any(symbol in text for symbol in ["+", "-", "*", "/", "**"]):
        print("🤔 Router thinking... I see math symbols! Using calculator.")
        return "calculator"
    else:
        print("🤔 Router thinking... No math symbols. Using search.")
        return "search"

# 🗺️ STEP 6: Build the Graph (The Road Map)
# This connects everything together like a map
print("🏗️ Building the chatbot graph...")

# Create a new graph with our state
graph = StateGraph(AgentState)

# Add the two tools as "nodes" (like stops on a map)
graph.add_node("calculator", calculator_tool)
graph.add_node("search", search_tool)

# Add the router that decides which path to take
graph.add_conditional_edges(
    "__start__",  # Start here
    router,       # Use the router to decide
    {
        "calculator": "calculator",  # If router says "calculator", go to calculator
        "search": "search"            # If router says "search", go to search
    }
)

# Set both tools as possible end points
graph.add_edge("calculator", END)
graph.add_edge("search", END)

# Compile the graph (make it ready to use)
app = graph.compile()

print("✅ Chatbot is ready!\n")

# ▶️ STEP 7: Run the Chatbot
# This is the main loop where you can chat with the bot
print("=" * 50)
print("🤖 ROUTER CHATBOT - Phase 1")
print("=" * 50)
print("Try these examples:")
print("  • Type: 5+5")
print("  • Type: 10*3")
print("  • Type: What is AI")
print("  • Type: Who is Elon Musk")
print("  • Type: quit (to exit)")
print("=" * 50)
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
        "user_input": message
    })
    
    # Print the result
    print(f"Bot: {result['result']}\n")
