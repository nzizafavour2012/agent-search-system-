"""
Example Usage - Demonstrates the agent search system
"""
from search_engine import AgentSearchSystem


def main():
    # Initialize the search system
    search_system = AgentSearchSystem()
    
    # Example 1: Register some sample agents
    print("=" * 60)
    print("EXAMPLE 1: Registering Agents")
    print("=" * 60)
    
    sample_agents = [
        {
            'id': 'agent_001',
            'name': 'Data Analyzer',
            'description': 'Analyzes data and generates insights',
            'capabilities': ['data_processing', 'statistical_analysis', 'visualization'],
            'tags': ['analytics', 'data', 'statistics'],
            'version': '1.0.0',
            'author': 'DataTeam'
        },
        {
            'id': 'agent_002',
            'name': 'Document Processor',
            'description': 'Processes and extracts information from documents',
            'capabilities': ['document_parsing', 'text_extraction', 'summarization'],
            'tags': ['documents', 'nlp', 'text'],
            'version': '1.2.0',
            'author': 'NLPTeam'
        },
        {
            'id': 'agent_003',
            'name': 'API Gateway',
            'description': 'Routes requests to appropriate microservices',
            'capabilities': ['routing', 'load_balancing', 'monitoring'],
            'tags': ['api', 'microservices', 'gateway'],
            'version': '2.0.0',
            'author': 'InfraTeam'
        },
        {
            'id': 'agent_004',
            'name': 'Code Generator',
            'description': 'Generates code snippets and templates',
            'capabilities': ['code_generation', 'template_creation', 'refactoring'],
            'tags': ['coding', 'generation', 'development'],
            'version': '1.5.0',
            'author': 'DevTeam'
        }
    ]
    
    for agent in sample_agents:
        if search_system.register_and_index_agent(agent):
            print(f"✓ Registered: {agent['name']}")
        else:
            print(f"✗ Failed to register: {agent['name']}")
    
    # Example 2: Registry Search
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Registry Search (by name/tags)")
    print("=" * 60)
    
    registry_results = search_system.search_agents("data", "registry")
    print(f"\nSearch results for 'data':")
    for agent in registry_results.get('registry', []):
        print(f"  - {agent['name']}: {agent['description']}")
    
    # Example 3: Semantic Search
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Semantic Search (by meaning)")
    print("=" * 60)
    
    semantic_results = search_system.search_agents("document handling", "semantic")
    print(f"\nSemantic search results for 'document handling':")
    for result in semantic_results.get('semantic', [])[:3]:
        relevance = result.get('relevance_score', 0)
        name = result.get('title', result.get('name', 'Unknown'))
        print(f"  - {name} (relevance: {relevance:.2f})")
    
    # Example 4: Capability Search
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Capability Search")
    print("=" * 60)
    
    capability_results = search_system.search_agents("processing", "capability")
    print(f"\nAgents with 'processing' capability:")
    for agent in capability_results.get('capability', []):
        print(f"  - {agent['name']}")
    
    # Example 5: Task-based Recommendations
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Task-based Recommendations")
    print("=" * 60)
    
    task = "I need to analyze customer data and generate a report"
    recommendations = search_system.get_agent_recommendations(task, top_n=3)
    print(f"\nRecommended agents for task: '{task}':")
    for rec in recommendations:
        score = rec.get('relevance_score', 0)
        print(f"  - {rec['name']} (match score: {score:.2f})")
    
    # Example 6: Composite Search
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Composite Search (all sources)")
    print("=" * 60)
    
    composite = search_system.composite_search(
        query="code generation",
        include_agents=True,
        include_web=False,  # Set to True to include web search
        include_documents=False
    )
    
    print(f"\nComposite search results:")
    print(f"  Agents found: {composite['summary'].get('agents_found', 0)}")
    
    if composite['agents']:
        print(f"\n  Top agents:")
        all_agents = []
        for agent_list in composite['agents'].values():
            all_agents.extend(agent_list)
        for agent in all_agents[:2]:
            print(f"    - {agent.get('name', 'Unknown')}")
    
    # Example 7: Search Statistics
    print("\n" + "=" * 60)
    print("EXAMPLE 7: Search System Statistics")
    print("=" * 60)
    
    stats = search_system.get_search_stats()
    print(f"\nSystem Statistics:")
    print(f"  Total agents indexed: {stats['agents']}")
    print(f"  Semantic indexing active: {stats['semantic_indexed']}")
    print(f"  Documents indexed: {stats['documents']['total_documents']}")
    
    # Example 8: Advanced Semantic Analysis
    print("\n" + "=" * 60)
    print("EXAMPLE 8: Advanced Semantic Analysis")
    print("=" * 60)
    
    # Get keywords from a query
    keywords = search_system.semantic.get_keywords(
        "data analysis and visualization for business intelligence",
        top_n=5
    )
    print(f"\nTop keywords from query:")
    for keyword in keywords:
        print(f"  - {keyword}")
    
    # Example 9: Web Search (if enabled)
    print("\n" + "=" * 60)
    print("EXAMPLE 9: Web Search")
    print("=" * 60)
    
    web_results = search_system.search_web("python machine learning", service="duckduckgo")
    print(f"\nWeb search results for 'python machine learning':")
    for result in web_results[:3]:
        print(f"  - {result['title']}")
        print(f"    URL: {result['url']}")
    
    # Example 10: Export Results
    print("\n" + "=" * 60)
    print("EXAMPLE 10: Export Results")
    print("=" * 60)
    
    all_agents = search_system.registry.get_all_agents()
    export = search_system.export_search_results({'agents': all_agents}, format='json')
    print(f"\nExported {len(all_agents)} agents to JSON format")
    print(f"First 200 characters:\n{export[:200]}...")


if __name__ == "__main__":
    main()
