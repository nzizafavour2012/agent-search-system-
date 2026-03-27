"""
Interactive Demo - Easy way to see the Agent Search System in action
"""
from search_engine import AgentSearchSystem
import time


def print_header(title):
    """Print a styled header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_section(title):
    """Print a section title."""
    print(f"\n📌 {title}")
    print("-" * 70)


def demo():
    """Run the interactive demo."""
    
    # Initialize
    print_header("🤖 AGENT SEARCH SYSTEM - DEMO")
    print("Starting agent search system...")
    search_system = AgentSearchSystem()
    time.sleep(0.5)
    
    # Step 1: Register some agents
    print_section("Step 1: Registering Sample Agents")
    
    agents_to_register = [
        {
            'id': 'agent_001',
            'name': 'Data Analyzer',
            'description': 'Analyzes data and generates insights from CSV, JSON files',
            'capabilities': ['data_analysis', 'visualization', 'reporting'],
            'tags': ['analytics', 'data', 'statistics'],
            'version': '1.0.0',
            'author': 'DataTeam'
        },
        {
            'id': 'agent_002',
            'name': 'Document Processor',
            'description': 'Processes documents, extracts text, creates summaries',
            'capabilities': ['document_parsing', 'text_extraction', 'summarization'],
            'tags': ['documents', 'nlp', 'text'],
            'version': '1.2.0',
            'author': 'NLPTeam'
        },
        {
            'id': 'agent_003',
            'name': 'Code Helper',
            'description': 'Generates code snippets and helps with programming tasks',
            'capabilities': ['code_generation', 'debugging', 'refactoring'],
            'tags': ['coding', 'development', 'programming'],
            'version': '2.0.0',
            'author': 'DevTeam'
        },
        {
            'id': 'agent_004',
            'name': 'API Gateway',
            'description': 'Routes requests and manages microservice communications',
            'capabilities': ['routing', 'load_balancing', 'monitoring'],
            'tags': ['api', 'microservices', 'infrastructure'],
            'version': '1.5.0',
            'author': 'InfraTeam'
        }
    ]
    
    for agent in agents_to_register:
        search_system.register_and_index_agent(agent)
        print(f"  ✅ {agent['name']:<25} | Tags: {', '.join(agent['tags'])}")
        time.sleep(0.2)
    
    # Step 2: Simple keyword search
    print_section("Step 2: Keyword Search (Registry Search)")
    print("Query: 'data'")
    results = search_system.search_agents("data", "registry")
    for agent in results.get('registry', []):
        print(f"  🔹 {agent['name']:<25} | {agent['description'][:45]}...")
    
    # Step 3: Semantic search
    print_section("Step 3: Semantic Search (by meaning)")
    print("Query: 'document handling and text work'")
    results = search_system.search_agents("document handling and text work", "semantic")
    for result in results.get('semantic', [])[:3]:
        score = result.get('relevance_score', 0)
        name = result.get('title', result.get('name', 'Unknown'))
        bar = "█" * int(score * 10) + "░" * (10 - int(score * 10))
        print(f"  🔹 {name:<25} | Relevance: [{bar}] {score:.1%}")
    
    # Step 4: Capability search
    print_section("Step 4: Search by Capability")
    print("Query: Looking for 'data_analysis'")
    results = search_system.search_agents("data_analysis", "capability")
    for agent in results.get('capability', []):
        caps = ", ".join(agent['capabilities'][:2])
        print(f"  🔹 {agent['name']:<25} | Can do: {caps}")
    
    # Step 5: Task recommendations
    print_section("Step 5: Task-Based Recommendations")
    print("Task: 'I need to analyze customer data and make a report'")
    recommendations = search_system.get_agent_recommendations(
        "I need to analyze customer data and make a report",
        top_n=3
    )
    for i, agent in enumerate(recommendations, 1):
        score = agent.get('relevance_score', 0)
        print(f"  {i}. {agent.get('title', agent.get('name')):<20} | Match: {score:.1%}")
        desc = agent.get('description', 'Data Analyzer')[:50]
        print(f"     └─ {desc}...")
    
    # Step 6: Statistics
    print_section("Step 6: System Statistics")
    stats = search_system.get_search_stats()
    print(f"  Total Agents Registered:     {stats['agents']}")
    print(f"  Documents Indexed:           {stats['documents']['total_documents']}")
    print(f"  Semantic Indexing Active:    {stats['semantic_indexed']}")
    print(f"  Total Words Indexed:         {stats['documents']['total_words']}")
    
    # Step 7: Web search (optional, slower)
    print_section("Step 7: Web Search (DuckDuckGo)")
    print("Query: 'python data analysis' (searching web...)")
    web_results = search_system.search_web("python data analysis", service="duckduckgo")
    for i, result in enumerate(web_results[:3], 1):
        print(f"  {i}. {result['title']:<40}")
        print(f"     └─ {result['snippet'][:60]}...")
    
    # Step 8: Export options
    print_section("Step 8: Export Options")
    all_agents = search_system.registry.get_all_agents()
    json_output = search_system.export_search_results({'agents': all_agents}, format='json')
    print(f"  JSON Export:  {len(json_output)} characters")
    print(f"  Sample JSON:  {json_output[:100]}...")
    
    # Final summary
    print_header("✨ DEMO COMPLETE!")
    print("""
  You just saw:
  ✅ Agent Registration
  ✅ Keyword Search (exact matching)
  ✅ Semantic Search (meaning-based)
  ✅ Capability Search
  ✅ Task Recommendations
  ✅ Web Search
  ✅ Statistics & Export
  
  Next Steps:
  • Modify agents in the code
  • Try different search queries
  • Index your own documents
  • Integrate into your project
  
  📖 See README.md for full documentation
  🚀 See QUICKSTART.md for more examples
    """)
    print("=" * 70 + "\n")


if __name__ == "__main__":
    try:
        demo()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
