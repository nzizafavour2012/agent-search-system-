# Quick Start Guide - Agent Search System

## Installation (5 minutes)

### 1. Install Dependencies
```bash
cd c:\Users\Student\Desktop\agent
pip install -r requirements.txt
```

### 2. Verify Installation
```bash
python -c "import requests, numpy, sklearn, bs4; print('All dependencies installed!')"
```

## Running Examples (5-10 minutes)

### Basic Example
```bash
python example_usage.py
```

This will:
- Register 4 sample agents
- Perform registry search
- Perform semantic search
- Search by capability
- Get task-based recommendations
- Show web search results
- Display system statistics

## Common Use Cases

### Use Case 1: Register Your First Agent
```python
from search_engine import AgentSearchSystem

search_system = AgentSearchSystem()

my_agent = {
    'id': 'my_agent_001',
    'name': 'My Custom Agent',
    'description': 'Does something useful',
    'capabilities': ['feature1', 'feature2'],
    'tags': ['custom', 'new'],
    'version': '1.0.0',
    'author': 'Your Name'
}

search_system.register_and_index_agent(my_agent)
print("Agent registered successfully!")
```

### Use Case 2: Search for an Agent by Name
```python
results = search_system.search_agents("data", search_type="registry")

for agent in results['registry']:
    print(f"Found: {agent['name']} - {agent['description']}")
```

### Use Case 3: Find Agents by Capability
```python
results = search_system.search_agents("processing", search_type="capability")

for agent in results['capability']:
    print(f"Agent {agent['name']} can: {agent['capabilities']}")
```

### Use Case 4: Get Recommendations for Your Task
```python
task = "I need to analyze customer behavior and generate insights"

recommendations = search_system.get_agent_recommendations(task, top_n=3)

for agent in recommendations:
    print(f"Recommended: {agent['name']} (match: {agent['relevance_score']:.2%})")
```

### Use Case 5: Search the Web
```python
# Search GitHub for machine learning repositories
results = search_system.search_web("python machine learning", service="github")

for repo in results[:3]:
    print(f"Repository: {repo['name']}")
    print(f"Stars: {repo['stars']}")
    print(f"URL: {repo['url']}\n")
```

### Use Case 6: Index Local Documents
```python
# Index all markdown files in docs folder
search_system.documents.index_directory(
    "./docs",
    file_types=['.md'],
    recursive=True
)

# Now search them
results = search_system.search_documents("configuration")

for doc in results:
    print(f"Found in: {doc['path']}")
    print(f"Occurrences: {doc['occurrences']}\n")
```

### Use Case 7: Comprehensive Search
```python
results = search_system.composite_search(
    query="machine learning",
    include_agents=True,
    include_web=True,
    include_documents=False
)

print(f"Agents found: {results['summary'].get('agents_found', 0)}")
print(f"Web results: {results['summary'].get('web_results', 0)}")

if results['agents']:
    print("\nTop Agent:")
    all_agents = []
    for agents_list in results['agents'].values():
        all_agents.extend(agents_list)
    if all_agents:
        print(f"  {all_agents[0]['name']}")
```

## Project Structure
```
agent/
├── agent_registry.py      # Agent database and search
├── semantic_search.py     # TF-IDF semantic search
├── web_search.py          # DuckDuckGo, GitHub, Stack Overflow
├── document_indexer.py    # Local document indexing
├── search_engine.py       # Unified search interface
├── example_usage.py       # Demo with all features
├── test_search_system.py  # Unit tests
├── requirements.txt       # Python dependencies
├── config.json           # Configuration settings
├── README.md             # Full documentation
├── API.md                # API reference
└── QUICKSTART.md         # This file
```

## Testing

### Run All Tests
```bash
python test_search_system.py
```

### Run Specific Test
```python
import unittest
from test_search_system import TestAgentRegistry

suite = unittest.TestLoader().loadTestsFromTestCase(TestAgentRegistry)
unittest.TextTestRunner(verbosity=2).run(suite)
```

## Database Files Created

After running the system, you'll have:
- `agents.db` - Agent registry database
- `documents.db` - Document index database

To reset: Delete these files and they'll be recreated on next run.

## Configuration

Edit `config.json` to customize:
- Semantic search parameters
- Web search timeouts
- Supported document formats
- Performance settings

## Troubleshooting

### Issue: Module not found errors
**Solution:** Run `pip install -r requirements.txt` again

### Issue: Database locked
**Solution:** Delete `.db` files and restart (they'll be recreated)

### Issue: Web search not working
**Solution:** Check internet connection, DuckDuckGo may rate-limit repeated requests

### Issue: Document indexing is slow
**Solution:** Use `file_types` parameter to limit file scanning, index in smaller batches

## Next Steps

1. **Explore the API**: Read `API.md` for full documentation
2. **Customize agents**: Modify `example_usage.py` with your own agents
3. **Integrate**: Use `AgentSearchSystem` in your own Python project
4. **Extend**: Add custom search backends in `search_engine.py`

## Performance Tips

1. **Semantic Search**: Index once, search many times
2. **Web Search**: Use web search sparingly (it's slower)
3. **Document Search**: Keep document directories organized
4. **Caching**: Store frequently searched results

## Advanced Features

### Semantic Text Analysis
```python
text = "deep learning neural networks"
keywords = search_system.semantic.get_keywords(text, top_n=5)
print(f"Key topics: {keywords}")
```

### Document Clustering
```python
clusters = search_system.semantic.cluster_documents(n_clusters=3)
for cluster_id, doc_indices in clusters.items():
    print(f"Cluster {cluster_id}: {len(doc_indices)} documents")
```

### Export Results (JSON/CSV)
```python
results = search_system.search_agents("analysis")
json_export = search_system.export_search_results(results, format='json')
csv_export = search_system.export_search_results(results, format='csv')
```

## Support & Debugging

### Enable Debug Output
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check System Health
```python
stats = search_system.get_search_stats()
print(f"Total agents: {stats['agents']}")
print(f"Documents indexed: {stats['documents']['total_documents']}")
print(f"Semantic indexing ready: {stats['semantic_indexed']}")
```

## File Size Reference

- `agents.db` with 100 agents: ~50-100 KB
- `documents.db` with 1000 documents: ~5-10 MB
- Total dependencies: ~200 MB

## Time Estimates

- Agent registration: < 10ms
- Registry search: < 50ms
- Semantic search (100 agents): < 100ms
- Document index (1000 files): 5-30 seconds
- Web search: 0.5-2 seconds (depends on service)

Enjoy using the Agent Search System! 🚀
