# 🤖 Graph Chatbot - LangGraph Learning Journey

A comprehensive learning project that builds 4 increasingly sophisticated AI chatbots using LangGraph, from basic routing to production-ready AI integration.

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd graph-chatbot

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run any phase
python main.py    # Phase 1: Basic Router
python main1.py   # Phase 2: Human-in-the-Loop
python main2.py   # Phase 3: Time Travel & Debugging
python main3.py   # Phase 4: Real AI Integration
```

## 📚 Learning Phases

| Phase | File | Description | Key Features |
|-------|------|-------------|--------------|
| **1** | `main.py` | Basic Router | Simple tool selection between calculator and search |
| **2** | `main1.py` | Human-in-the-Loop | Adds approval workflows for safety |
| **3** | `main2.py` | Time Travel & Debugging | State inspection, history, and editing |
| **4** | `main3.py` | Real AI Integration | Gemini AI + Tavily web search |

## 🎯 What You'll Learn

- **Graph-based AI architectures** using LangGraph
- **State management** and data flow
- **Human-in-the-loop** patterns for AI safety
- **Advanced debugging** with breakpoints and time travel
- **Real AI integration** with Gemini and web search APIs
- **Production-ready** AI application patterns

## 🧪 Example Usage

### Phase 1: Basic Router
```
You: 5+5
Bot: 10

You: What is AI
Bot: 🔍 Searching internet for: What is AI
```

### Phase 2: Human-in-the-Loop
```
You: 5+5
⚠️  HUMAN APPROVAL REQUIRED!
🤔 Do you approve this action? (yes/no): yes
Bot: 10
```

### Phase 3: Time Travel
```
You: 5+5
⚠️  BREAKPOINT!
🤔 Your choice: edit
New input: 10*10
Bot: 100
```

### Phase 4: Real AI
```
You: explain quantum physics
🤖 Bot: [Detailed AI explanation from Gemini]

You: latest AI news
🤖 Bot: [Real search results from Tavily]
```

## 🔑 API Setup (Phase 4)

For Phase 4, you'll need API keys:

1. **Gemini AI**: Already configured in the code
2. **Tavily Search**: Sign up at [tavily.com](https://tavily.com) for free API key

## 📁 Project Structure

```
graph-chatbot/
├── main.py          # Phase 1: Basic Router
├── main1.py         # Phase 2: Human-in-the-Loop
├── main2.py         # Phase 3: Time Travel
├── main3.py         # Phase 4: Real AI Integration
├── requirements.txt # Python dependencies
├── README.md        # This file
├── venv/           # Virtual environment
└── docs/           # Comprehensive documentation
```

## 🎓 Learning Path

1. **Start with Phase 1** - Understand basic concepts
2. **Progress to Phase 2** - Learn safety patterns
3. **Explore Phase 3** - Master debugging techniques
4. **Complete Phase 4** - Build production-ready AI

## 🤝 Contributing

Feel free to:
- Add new tools and capabilities
- Improve the documentation
- Create additional learning phases
- Share your modifications

## 📄 License

This project is for educational purposes. Feel free to use and modify for learning!

## 🆘 Need Help?

Check the comprehensive documentation in the `venv/` folder:
- `START_HERE.md` - Begin your journey
- `QUICKSTART.md` - 3-step setup guide
- `ALL_PHASES.md` - Complete overview
- `API_SETUP.md` - API configuration guide

---

**Happy learning! Build the future of AI! 🚀**