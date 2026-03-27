# 🚀 How to Run the Agent Search System

## 3 Ways to Use It

### **Option 1: Full Automated Demo** (Recommended First Time)
```bash
python demo.py
```
Shows all features automatically with nice formatting:
- Agent registration
- Multiple search types
- Task recommendations
- Statistics
- Web search
- Export options

**⏱️ Time:** ~5-10 seconds

---

### **Option 2: Interactive Menu** (Most Fun!)
```bash
python interactive.py
```
Choose what you want to do from a menu:
```
1. 🎬 Run Full Demo
2. 🔍 Search Agents by Keyword
3. 🧠 Semantic Search
4. 💡 Find by Capability
5. 📋 Get Task Recommendations
6. 🌐 Web Search
7. 📊 View Statistics
8. ➕ Register New Agent
9. 📁 Index Documents
0. ❌ Exit
```

**Perfect for:** Exploring features interactively

---

### **Option 3: Python Code (Advanced)**
```python
from search_engine import AgentSearchSystem

# Initialize
search_system = AgentSearchSystem()

# Register agents
agent = {
    'id': 'my_agent_001',
    'name': 'My Custom Agent',
    'description': 'Does something cool',
    'capabilities': ['feature1', 'feature2'],
    'tags': ['custom', 'new'],
    'version': '1.0.0',
    'author': 'You'
}
search_system.register_and_index_agent(agent)

# Search
results = search_system.search_agents("feature")
recommendations = search_system.get_agent_recommendations("I need to...")

# Export
json_export = search_system.export_search_results(results, format='json')
```

**Perfect for:** Integration into your projects

---

## Quick Start (Copy & Paste)

### 1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 2. **Run Demo**
```bash
python demo.py
```

### 3. **Try Interactive Menu**
```bash
python interactive.py
```

---

## What You'll See

### Demo Output Example:
```
======================================================================
  🤖 AGENT SEARCH SYSTEM - DEMO
======================================================================

📌 Step 1: Registering Sample Agents
----------------------------------------------------------------------
  ✅ Data Analyzer             | Tags: analytics, data, statistics
  ✅ Document Processor        | Tags: documents, nlp, text
  ✅ Code Helper               | Tags: coding, development, programming

📌 Step 2: Keyword Search (Registry Search)
----------------------------------------------------------------------
Query: 'data'
  🔹 Data Analyzer             | Analyzes data and generates insights...

📌 Step 3: Semantic Search (by meaning)
----------------------------------------------------------------------
Query: 'document handling and text work'
  🔹 Document Processor        | Relevance: [████░░░░░░] 44.2%

... and more!
```

---

## Troubleshooting

### **Issue: "Module not found" error**
```bash
pip install -r requirements.txt
```

### **Issue: Database locked error**
```bash
# Delete old databases
del agents.db documents.db
python demo.py
```

### **Issue: Web search not working**
- Check internet connection
- DuckDuckGo may rate-limit rapid requests
- Try GitHub or Stack Overflow search instead

### **Issue: Slow performance**
- First run indexes documents - this takes time
- Subsequent runs are much faster
- Limit `top_k` parameter for faster results

---

## File Structure

```
agent/
├── demo.py              🎬 Automated demo with nice output
├── interactive.py       🎮 Interactive menu interface
├── example_usage.py     📚 Detailed examples (advanced)
├── search_engine.py     🔧 Main system (don't modify)
├── agent_registry.py    📊 Agent database
├── semantic_search.py   🧠 AI search
├── web_search.py        🌐 Web integration
├── document_indexer.py  📁 File indexing
├── requirements.txt     📦 Dependencies
├── config.json          ⚙️  Settings
├── README.md            📖 Full docs
├── API.md               📝 Technical API reference
└── QUICKSTART.md        🚀 Quick examples
```

---

## Next Steps

1. **Run the demo**: `python demo.py`
2. **Try interactive menu**: `python interactive.py`
3. **Register your own agents**
4. **Index your documents**
5. **Integrate into your code** (see examples)

---

## Performance Tips

| Operation | Speed | Notes |
|-----------|-------|-------|
| Register agent | <10ms | Very fast |
| Keyword search | <50ms | Instant |
| Semantic search | <100ms | Uses indexing |
| Web search | 0.5-2s | Depends on internet |
| Index 1000 docs | 5-30s | One-time cost |

---

## Need Help?

- 📖 **Full Documentation**: See `README.md`
- 🔧 **Technical API**: See `API.md`
- 📚 **Code Examples**: See `QUICKSTART.md`
- 💻 **Try the demo**: `python demo.py`

Enjoy! 🎉
