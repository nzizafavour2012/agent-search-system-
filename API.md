# Agent Search System API Reference

## Core Classes

### AgentSearchSystem

The main unified interface for all search operations.

#### Methods

##### `__init__(registry_db="agents.db", document_db="documents.db")`
Initialize the search system with database paths.

```python
search_system = AgentSearchSystem()
```

---

##### `search_agents(query, search_type="all")`
Search for agents using specified search method.

**Parameters:**
- `query` (str): Search query
- `search_type` (str): One of 'registry', 'semantic', 'capability', or 'all'

**Returns:** Dict with search results by type

**Example:**
```python
results = search_system.search_agents("data analysis", search_type="semantic")
# Output: {
#   'semantic': [
#     {'id': '...', 'name': '...', 'relevance_score': 0.85}
#   ]
# }
```

---

##### `search_web(query, service="duckduckgo")`
Perform web search across multiple services.

**Parameters:**
- `query` (str): Search query
- `service` (str): One of 'duckduckgo', 'google', 'github', 'stackoverflow'

**Returns:** List of search results

**Example:**
```python
results = search_system.search_web("python async", service="github")
# Returns repositories related to async Python
```

---

##### `search_documents(query, directory=None, file_types=None)`
Search indexed documents.

**Parameters:**
- `query` (str): Search query
- `directory` (str, optional): Directory to index first
- `file_types` (list, optional): File extensions to search

**Returns:** List of matching documents

**Example:**
```python
results = search_system.search_documents(
    "configuration",
    directory="./docs",
    file_types=['.md', '.txt']
)
```

---

##### `composite_search(query, include_agents=True, include_web=True, include_documents=False, document_dir=None)`
Perform comprehensive search across all sources.

**Parameters:**
- `query` (str): Search query
- `include_agents` (bool): Include agent registry search
- `include_web` (bool): Include web search
- `include_documents` (bool): Include document search
- `document_dir` (str, optional): Directory to index for documents

**Returns:** Dict with aggregated results

**Example:**
```python
results = search_system.composite_search(
    "machine learning frameworks",
    include_agents=True,
    include_web=True,
    include_documents=True,
    document_dir="./docs"
)
```

---

##### `get_agent_recommendations(task, top_n=5)`
Get agent recommendations for a specific task.

**Parameters:**
- `task` (str): Task description
- `top_n` (int): Number of recommendations

**Returns:** List of recommended agents with relevance scores

**Example:**
```python
recommendations = search_system.get_agent_recommendations(
    "I need to process CSV files and generate reports",
    top_n=3
)
```

---

##### `register_and_index_agent(agent_data)`
Register a new agent and update indexes.

**Parameters:**
- `agent_data` (Dict): Agent information
  - `id` (str): Unique identifier
  - `name` (str): Agent name
  - `description` (str): Agent description
  - `capabilities` (list): List of capabilities
  - `tags` (list): Tags for categorization
  - `version` (str): Version number
  - `author` (str): Creator name

**Returns:** bool - Success status

**Example:**
```python
agent = {
    'id': 'analyzer_001',
    'name': 'Data Analyzer',
    'description': 'Analyzes CSV and JSON data',
    'capabilities': ['csv_parsing', 'json_parsing', 'analytics'],
    'tags': ['data', 'analysis'],
    'version': '1.0.0',
    'author': 'DataTeam'
}
success = search_system.register_and_index_agent(agent)
```

---

##### `get_search_stats()`
Get statistics about indexed content.

**Returns:** Dict with system statistics

**Example:**
```python
stats = search_system.get_search_stats()
# {
#   'agents': 42,
#   'documents': {'total_documents': 150, 'total_size_bytes': 5242880, ...},
#   'semantic_indexed': True
# }
```

---

##### `export_search_results(results, format="json")`
Export search results in specified format.

**Parameters:**
- `results` (Dict): Search results to export
- `format` (str): 'json' or 'csv'

**Returns:** Formatted string (JSON or CSV)

**Example:**
```python
json_output = search_system.export_search_results(results, format="json")
csv_output = search_system.export_search_results(results, format="csv")
```

---

### AgentRegistry

Manages agent metadata and registration.

#### Methods

##### `register_agent(agent_data)`
Register a new agent.

**Example:**
```python
registry = AgentRegistry()
registry.register_agent(agent_data)
```

---

##### `search_agents(query="", filters=None)`
Search agents by name, description, or tags.

**Parameters:**
- `query` (str): Search term
- `filters` (Dict, optional): Filter by 'version' or 'author'

**Example:**
```python
agents = registry.search_agents("database", filters={'author': 'DataTeam'})
```

---

##### `get_agent_by_capability(capability)`
Find agents supporting a specific capability.

**Example:**
```python
agents = registry.get_agent_by_capability("csv_processing")
```

---

##### `update_agent_metrics(agent_id, performance, reliability, used=True)`
Update agent performance metrics.

**Example:**
```python
registry.update_agent_metrics('agent_001', performance=0.95, reliability=0.99)
```

---

##### `get_all_agents()`
Retrieve all registered agents.

**Returns:** List of all agent dictionaries

---

### SemanticSearchEngine

Performs semantic search using TF-IDF and similarity metrics.

#### Methods

##### `index_documents(documents)`
Index documents for semantic search.

**Parameters:**
- `documents` (list): List of dicts with 'title' and 'content'

---

##### `search(query, top_k=5, threshold=0.0)`
Search indexed documents.

**Parameters:**
- `query` (str): Search query
- `top_k` (int): Number of results
- `threshold` (float): Minimum relevance score

**Returns:** List of (index, similarity_score) tuples

---

##### `search_with_details(query, top_k=5)`
Search and return full document details.

**Returns:** List of documents with relevance scores

---

##### `similarity_score(text1, text2)`
Calculate similarity between two texts.

**Returns:** float between 0 and 1

---

##### `get_keywords(text, top_n=10)`
Extract top keywords from text.

**Returns:** List of keywords

---

##### `cluster_documents(n_clusters=3)`
Cluster documents by similarity.

**Returns:** Dict mapping cluster IDs to document indices

---

### WebSearchEngine

Integrates multiple web search services.

#### Methods

##### `search_duckduckgo(query, max_results=10)`
Search using DuckDuckGo (privacy-friendly).

**Returns:** List of search results

---

##### `search_github(query, language=None, sort="stars")`
Search GitHub repositories.

**Parameters:**
- `language` (str, optional): Programming language filter

**Returns:** List of repository results

---

##### `search_stackoverflow(query, max_results=5)`
Search Stack Overflow questions.

**Returns:** List of questions with answers count, score

---

##### `fetch_page_content(url, extract_text=True)`
Fetch and parse webpage content.

**Returns:** Dict with title, text, status_code

---

### DocumentIndexer

Indexes and searches local documents.

#### Methods

##### `index_directory(directory, file_types=None, recursive=True)`
Index all documents in a directory.

**Returns:** int - Number of documents indexed

---

##### `index_document(file_path, tags=None)`
Index a single document.

**Returns:** bool - Success status

---

##### `search_documents(query, file_types=None)`
Search indexed documents.

**Returns:** List of matching documents

---

##### `get_document(doc_id)`
Retrieve full document content.

**Returns:** Dict with document data or None

---

##### `get_index_stats()`
Get indexing statistics.

**Returns:** Dict with stats

---

## Data Structures

### Agent Object
```json
{
  "id": "unique_id",
  "name": "Agent Name",
  "description": "What the agent does",
  "capabilities": ["capability1", "capability2"],
  "created_at": "2024-03-27T10:00:00",
  "updated_at": "2024-03-27T10:00:00",
  "tags": ["tag1", "tag2"],
  "version": "1.0.0",
  "author": "Creator Name"
}
```

### Search Result Object
```json
{
  "id": "result_id",
  "title": "Result Title",
  "relevance_score": 0.85,
  "snippet": "Relevant excerpt...",
  "url": "https://example.com"
}
```

### Composite Search Result
```json
{
  "query": "search query",
  "agents": {
    "registry": [...],
    "semantic": [...],
    "capability": [...]
  },
  "web": [...],
  "documents": [...],
  "summary": {
    "agents_found": 5,
    "web_results": 10,
    "documents_found": 3
  }
}
```

## Error Handling

All methods include exception handling and return appropriate empty collections or False on error.

```python
try:
    results = search_system.search_agents("query")
except Exception as e:
    print(f"Search failed: {e}")
```

## Performance Tips

1. **Pre-index documents**: Index documents once, search multiple times
2. **Cache results**: Store frequently searched queries
3. **Use specific search types**: Use 'registry' instead of 'all' when possible
4. **Limit web searches**: Web searches are slower, use sparingly
5. **Semantic indexing**: Automatically done on first semantic search

## Rate Limiting

- DuckDuckGo: None (no API key required)
- GitHub API: 60 requests/hour (unauthenticated), 5000/hour (authenticated)
- Stack Overflow API: Minimal limits
- Google Custom Search: 100 queries/day (free tier)

## Threading & Concurrency

For multi-threaded use, create separate instances:

```python
from concurrent.futures import ThreadPoolExecutor

def worker(query):
    search_system = AgentSearchSystem()
    return search_system.search_agents(query)

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(worker, queries))
```
