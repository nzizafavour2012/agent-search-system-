"""
Summary: How to Run the Agent Search System
"""

print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                  🚀 HOW TO RUN AGENT SEARCH SYSTEM                       ║
╚═══════════════════════════════════════════════════════════════════════════╝

✅ THREE WAYS TO USE IT:

┌─────────────────────────────────────────────────────────────────────────┐
│ 1️⃣  AUTOMATED DEMO (Recommended First Time)                             │
├─────────────────────────────────────────────────────────────────────────┤
│   $ python demo.py                                                      │
│                                                                         │
│   Shows:                                                                │
│   • Agent registration                                                  │
│   • Keyword search                                                      │
│   • Semantic search                                                     │
│   • Capability search                                                   │
│   • Task recommendations                                                │
│   • Web search results                                                  │
│   • Statistics                                                          │
│   • Export options                                                      │
│                                                                         │
│   ⏱️  Time: 5-10 seconds                                               │
│   👍 Best for: First-time users                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 2️⃣  INTERACTIVE MENU (Most Fun!)                                        │
├─────────────────────────────────────────────────────────────────────────┤
│   $ python interactive.py                                               │
│                                                                         │
│   Menu options:                                                         │
│   1. 🎬 Run Full Demo                                                    │
│   2. 🔍 Search Agents by Keyword                                        │
│   3. 🧠 Semantic Search                                                 │
│   4. 💡 Find by Capability                                              │
│   5. 📋 Get Task Recommendations                                        │
│   6. 🌐 Web Search                                                      │
│   7. 📊 View Statistics                                                 │
│   8. ➕ Register New Agent                                              │
│   9. 📁 Index Local Documents                                           │
│   0. ❌ Exit                                                             │
│                                                                         │
│   👍 Best for: Exploring interactively                                  │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 3️⃣  PYTHON CODE (Integration)                                           │
├─────────────────────────────────────────────────────────────────────────┤
│   from search_engine import AgentSearchSystem                           │
│                                                                         │
│   search_system = AgentSearchSystem()                                   │
│                                                                         │
│   # Search                                                              │
│   results = search_system.search_agents("data")                         │
│                                                                         │
│   # Get recommendations                                                 │
│   recs = search_system.get_agent_recommendations("I need...")           │
│                                                                         │
│   # Web search                                                          │
│   web = search_system.search_web("python")                              │
│                                                                         │
│   # Export results                                                      │
│   json = search_system.export_search_results(results)                   │
│                                                                         │
│   👍 Best for: Custom integration                                       │
└─────────────────────────────────────────────────────────────────────────┘


📊 WHAT YOU'LL SEE:

From demo.py:
═══════════════════════════════════════════════════════════════════════════

  ✅ Data Analyzer             | Tags: analytics, data, statistics
  ✅ Document Processor        | Tags: documents, nlp, text
  ✅ Code Helper               | Tags: coding, development, programming
  ✅ API Gateway               | Tags: api, microservices, infrastructure

Query: 'data'
  🔹 Data Analyzer             | Analyzes data and generates insights...

Query: 'document handling and text work'
  🔹 Document Processor        | Relevance: [████░░░░░░] 44.2%

Query result for 'data_analysis' capability:
  🔹 Data Analyzer             | Can do: data_analysis, visualization

Recommendations for task: 'I need to analyze customer data and make a report'
  1. Data Analyzer        | Match: 57.4%
     └─ Analyzes data and generates insights...
  2. Document Processor   | Match: 0.0%
  3. Code Helper          | Match: 0.0%

📊 System Statistics:
  Total Agents Registered:     4
  Documents Indexed:           0
  Semantic Indexing Active:    True
  Total Words Indexed:         0

═══════════════════════════════════════════════════════════════════════════


🎯 QUICK START:

Step 1: Install dependencies
   $ pip install -r requirements.txt

Step 2: Run the demo
   $ python demo.py

Step 3 (Optional): Interactive menu
   $ python interactive.py

Step 4 (Optional): Use in your code
   from search_engine import AgentSearchSystem
   search_system = AgentSearchSystem()
   # ... your code


📁 FILES CREATED:

demo.py ...................... 🎬 Automated demo (TRY THIS FIRST!)
interactive.py ............... 🎮 Interactive menu
search_engine.py ............. 🔧 Main system
agent_registry.py ............ 📊 Agent database
semantic_search.py ........... 🧠 AI search engine
web_search.py ................ 🌐 Web integration
document_indexer.py .......... 📁 File indexing
example_usage.py ............. 📚 Advanced examples
test_search_system.py ........ ✅ Unit tests
README.md ..................... 📖 Full documentation
API.md ........................ 📝 API reference
QUICKSTART.md ................. 🚀 Quick examples
RUN.md ........................ 🎯 How to run guide
config.json ................... ⚙️  Configuration


✨ KEY FEATURES:

✅ Agent Registry Search (by name, tags, filters)
✅ Semantic Search (find by meaning, not just keywords)
✅ Capability-based Search (find agents that can do X)
✅ Task Recommendations (get best agents for your task)
✅ Web Search (DuckDuckGo, GitHub, Stack Overflow)
✅ Document Indexing (search local files)
✅ Performance Tracking (reliability metrics)
✅ Export Results (JSON, CSV formats)
✅ Composite Search (search everything at once)


🚀 NEXT STEPS:

1. Run: python demo.py
2. Explore: python interactive.py
3. Read: README.md or RUN.md
4. Customize: Modify config.json
5. Integrate: See QUICKSTART.md for code examples


💡 TIPS:

• Web search is slower (0.5-2 seconds) due to network
• Keyword search is fastest (< 50ms)
• Semantic search is smart but slower (< 100ms)
• Indexing is one-time cost, subsequent searches are fast
• Works offline (except web search)
• SQLite databases persist between runs


📞 SUPPORT:

Full docs: README.md
API Reference: API.md
Quick examples: QUICKSTART.md
This guide: RUN.md


Made with ❤️  for agent discovery!
═══════════════════════════════════════════════════════════════════════════
""")
