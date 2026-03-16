# 📦 STEP 1: Import the tools we need
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
import json

# 🎒 STEP 2: Create the State (The Backpack)
# This is like a backpack that carries information through the chatbot
class AgentState(TypedDict):
    user_input: str      # What the user types
    tool: str            # Which tool to use (calculator or search)
    result: str          # The answer we get
    approved: bool       # Did the human approve the action?
    history: list        # NEW! Track all steps taken

# 🔧 STEP 3: Create the Calculator Tool
def calculator_tool(state):
    """This tool does math calculations"""
    expression = state["user_input"]
    try:
        result = str(eval(expression))
        print(f"✅ Calculator executed: {expression} = {result}")
    except:
        result = "Invalid math expression"
    
    # Add to history
    history = state.get("history", [])
    history.append({"step": "calculator", "action": f"Calculated {expression}", "result": result})
    
    return {"result": result, "history": history}

# 🔍 STEP 4: Create the Search Tool
def search_tool(state):
    """This tool searches for information"""
    query = state["user_input"]
    result = f"🔍 Searching internet for: {query}"
    print(f"✅ Search tool executed!")
    
    # Add to history
    history = state.get("history", [])
    history.append({"step": "search", "action": f"Searched for {query}", "result": result})
    
    return {"result": result, "history": history}

# 🧠 STEP 5: Create the Router (The Brain)
def router(state):
    """This is the brain that decides: calculator or search?"""
    text = state["user_input"]
    
    # Add to history
    history = state.get("history", [])
    
    if any(symbol in text for symbol in ["+", "-", "*", "/", "**"]):
        print("🤔 Router thinking... I see math symbols! Needs approval first.")
        history.append({"step": "router", "decision": "calculator", "reason": "Math symbols detected"})
        return "approval"
    else:
        print("🤔 Router thinking... No math symbols. Using search (no approval needed).")
        history.append({"step": "router", "decision": "search", "reason": "No math symbols"})
        return "search"

# 🚦 STEP 6: Add Approval Node (Human-in-the-Loop)
def approval_step(state):
    """This is where the human decides: yes or no?"""
    print("\n" + "="*60)
    print("⚠️  HUMAN APPROVAL REQUIRED - BREAKPOINT!")
    print("="*60)
    print(f"📋 Action: Run calculator on '{state['user_input']}'")
    
    # 🔍 PHASE 3: Show current state (Time Travel View)
    print("\n🔍 CURRENT STATE (Time Travel View):")
    print("-" * 60)
    print(f"  user_input: {state['user_input']}")
    print(f"  tool: {state.get('tool', 'Not set')}")
    print(f"  result: {state.get('result', 'Not set')}")
    print(f"  approved: {state.get('approved', False)}")
    print(f"  history steps: {len(state.get('history', []))}")
    print("-" * 60)
    
    # 🎮 PHASE 3: Time Travel Options
    print("\n🎮 TIME TRAVEL OPTIONS:")
    print("  1. Type 'yes' - Approve and continue")
    print("  2. Type 'no' - Reject and cancel")
    print("  3. Type 'inspect' - View full state details")
    print("  4. Type 'history' - View all steps taken")
    print("  5. Type 'edit' - Edit the user input before continuing")
    print("="*60)
    
    while True:
        choice = input("\n🤔 Your choice: ").lower().strip()
        
        if choice == "yes" or choice == "y":
            print("✅ Approved! Proceeding with calculation...\n")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "approved", "by": "human"})
            return {"approved": True, "history": history}
        
        elif choice == "no" or choice == "n":
            print("❌ Rejected! Action cancelled.\n")
            history = state.get("history", [])
            history.append({"step": "approval", "decision": "rejected", "by": "human"})
            return {"approved": False, "result": "Action cancelled by human", "history": history}
        
        elif choice == "inspect":
            # 🔍 Show full state in JSON format
            print("\n" + "="*60)
            print("🔍 FULL STATE INSPECTION:")
            print("="*60)
            print(json.dumps(dict(state), indent=2, default=str))
            print("="*60)
        
        elif choice == "history":
            # 📜 Show history of all steps
            print("\n" + "="*60)
            print("📜 EXECUTION HISTORY:")
            print("="*60)
            history = state.get("history", [])
            if history:
                for i, step in enumerate(history, 1):
                    print(f"\n{i}. {step.get('step', 'Unknown').upper()}")
                    for key, value in step.items():
                        if key != 'step':
                            print(f"   {key}: {value}")
            else:
                print("No history yet.")
            print("="*60)
        
        elif choice == "edit":
            # ✏️ Time Travel: Edit the input!
            print("\n" + "="*60)
            print("✏️  TIME TRAVEL: EDIT INPUT")
            print("="*60)
            print(f"Current input: {state['user_input']}")
            new_input = input("Enter new input (or press Enter to keep current): ").strip()
            
            if new_input:
                print(f"✅ Input changed from '{state['user_input']}' to '{new_input}'")
                print("🔄 Restarting from router with new input...")
                history = state.get("history", [])
                history.append({"step": "time_travel", "action": "edited_input", "old": state['user_input'], "new": new_input})
                # Return new state with edited input
                return {"user_input": new_input, "approved": False, "history": history, "result": "Input edited via time travel"}
            else:
                print("No changes made.")
        
        else:
            print("❌ Invalid choice. Please type: yes, no, inspect, history, or edit")

# 🧠 STEP 7: Decision After Approval
def approval_router(state):
    """After approval, decide: execute or end?"""
    if state.get("approved", False):
        print("➡️  Approval granted. Going to calculator...")
        return "calculator"
    else:
        # Check if input was edited
        if state.get("result") == "Input edited via time travel":
            print("➡️  Input was edited. Restarting from router...")
            return "restart"
        print("➡️  Approval denied. Ending...")
        return "end"

# 🔄 STEP 8: Restart Node (for Time Travel edits)
def restart_node(state):
    """Restart the flow with edited input"""
    print("🔄 Restarting with new input...")
    # Clear the time travel result
    return {"result": "", "approved": False}

# 🗺️ STEP 9: Build the Graph with Checkpoints (Time Travel!)
print("🏗️ Building the chatbot graph with Time Travel capabilities...")

# Create memory saver for checkpoints
memory = MemorySaver()

# Create a new graph with our state
graph = StateGraph(AgentState)

# Add the tools as "nodes"
graph.add_node("calculator", calculator_tool)
graph.add_node("search", search_tool)
graph.add_node("approval", approval_step)
graph.add_node("restart", restart_node)

# Add the router that decides which path to take
graph.add_conditional_edges(
    "__start__",
    router,
    {
        "approval": "approval",
        "search": "search"
    }
)

# After approval, decide what to do
graph.add_conditional_edges(
    "approval",
    approval_router,
    {
        "calculator": "calculator",
        "end": END,
        "restart": "restart"
    }
)

# After restart, go back to router
graph.add_conditional_edges(
    "restart",
    router,
    {
        "approval": "approval",
        "search": "search"
    }
)

# Set end points
graph.add_edge("calculator", END)
graph.add_edge("search", END)

# Compile with checkpointer for Time Travel!
app = graph.compile(checkpointer=memory)

print("✅ Chatbot with Time Travel is ready!\n")

# ▶️ STEP 10: Run the Chatbot with Time Travel
print("=" * 70)
print("🤖 ROUTER CHATBOT - Phase 3: TIME TRAVEL & BREAKPOINTS")
print("=" * 70)
print("📚 New Features:")
print("  • Pause at breakpoints (approval step)")
print("  • Inspect full state at any time")
print("  • View execution history")
print("  • Edit input and restart (Time Travel!)")
print()
print("🎯 Try these examples:")
print("  • Type: 5+5")
print("    → At approval, type 'inspect' to see state")
print("    → Or type 'edit' to change the input!")
print("  • Type: What is AI (runs automatically)")
print("  • Type: show history (view last execution history)")
print("  • Type: help (see all commands)")
print("  • Type: quit (to exit)")
print("=" * 70)
print()

# 🎮 The Flow Diagram with Time Travel:
print("📊 FLOW DIAGRAM WITH TIME TRAVEL:")
print("""
    User Message
         │
         ▼
      Router ←──────────┐
      /     \\            │
  Math?    Search       │
     │        │          │
     ▼        ▼          │
  Approval  Execute     │
     │                  │
  Breakpoint!           │
     │                  │
  Inspect/Edit?         │
     │                  │
  Yes → Edit ──────────┘ (Time Travel!)
     │
  No → Continue
     │
     ▼
  Execute
""")
print("=" * 70)
print()

# Session ID for checkpointing
session_id = 1

# Store last result for history viewing
last_result = None

while True:
    message = input("You: ")
    
    if message.lower() in ['quit', 'exit', 'bye']:
        print("👋 Goodbye!")
        break
    
    # 🎯 Special Commands (before routing)
    if message.lower() == 'show history':
        if last_result and last_result.get('history'):
            print("\n" + "="*70)
            print("📜 EXECUTION HISTORY (Last Query):")
            print("="*70)
            for i, step in enumerate(last_result['history'], 1):
                print(f"\n{i}. {step.get('step', 'Unknown').upper()}")
                for key, value in step.items():
                    if key != 'step':
                        print(f"   {key}: {value}")
            print("="*70)
        else:
            print("❌ No history available. Run a query first!")
        print()
        continue
    
    if message.lower() == 'help':
        print("\n" + "="*70)
        print("🆘 AVAILABLE COMMANDS:")
        print("="*70)
        print("  show history  - View execution history of last query")
        print("  help          - Show this help message")
        print("  quit          - Exit the chatbot")
        print("\nAt breakpoints, you can also use:")
        print("  inspect       - View full state")
        print("  history       - View steps taken so far")
        print("  edit          - Edit input and restart")
        print("  yes/no        - Approve or reject action")
        print("="*70)
        print()
        continue
    
    # Configuration for checkpointing
    config = {"configurable": {"thread_id": str(session_id)}}
    
    # Run the chatbot with checkpointing
    result = app.invoke({
        "user_input": message,
        "approved": False,
        "history": []
    }, config)
    
    # Store result for history viewing
    last_result = result
    
    # Print the result
    print(f"\n🤖 Bot: {result['result']}")
    
    # Show final history
    if result.get('history'):
        print(f"\n📊 Total steps taken: {len(result['history'])}")
        print("💡 Type 'show history' to see all steps")
    
    print("\n" + "-" * 70)
    
    session_id += 1
