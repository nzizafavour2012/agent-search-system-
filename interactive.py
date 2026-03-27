"""
Interactive Menu - Choose what you want to do
"""
from search_engine import AgentSearchSystem


def print_menu():
    """Display the main menu."""
    print("""
╔════════════════════════════════════════════════════════════════╗
║          🤖 AGENT SEARCH SYSTEM - INTERACTIVE MENU            ║
╚════════════════════════════════════════════════════════════════╝

Choose an option:
  1. 🎬 Run Full Demo (recommended for first time)
  2. 🔍 Search Agents by Keyword
  3. 🧠 Semantic Search (find similar agents)
  4. 💡 Find Agents by Capability
  5. 📋 Get Recommendations for a Task
  6. 🌐 Web Search
  7. 📊 View System Statistics
  8. ➕ Register a New Agent
  9. 📁 Index Local Documents
  0. ❌ Exit

Enter your choice (0-9): """)


def run_full_demo(search_system):
    """Run the full demo."""
    print("\n" + "="*60)
    print("Running full demo...")
    print("="*60)
    import demo
    # Re-initialize and run
    demo.demo()


def search_agents_keyword(search_system):
    """Search agents by keyword."""
    query = input("\nEnter search term: ").strip()
    if not query:
        print("❌ Please enter a search term")
        return
    
    results = search_system.search_agents(query, "registry")
    agents = results.get('registry', [])
    
    if not agents:
        print(f"❌ No agents found for '{query}'")
    else:
        print(f"\n✅ Found {len(agents)} agent(s):")
        for agent in agents:
            print(f"  • {agent['name']:<30} | {agent['description'][:50]}...")
            print(f"    Tags: {', '.join(agent['tags'])}")


def semantic_search_agents(search_system):
    """Semantic search for agents."""
    query = input("\nEnter task description: ").strip()
    if not query:
        print("❌ Please enter a task description")
        return
    
    results = search_system.search_agents(query, "semantic")
    agents = results.get('semantic', [])
    
    if not agents:
        print(f"❌ No agents found")
    else:
        print(f"\n✅ Top matches for '{query}':")
        for i, agent in enumerate(agents[:5], 1):
            score = agent.get('relevance_score', 0)
            name = agent.get('title', agent.get('name', 'Unknown'))
            bar = "█" * int(score * 20)
            print(f"  {i}. {name:<25} [{bar:<20}] {score:.1%}")


def search_by_capability(search_system):
    """Find agents by capability."""
    capability = input("\nEnter capability to search for: ").strip()
    if not capability:
        print("❌ Please enter a capability")
        return
    
    results = search_system.search_agents(capability, "capability")
    agents = results.get('capability', [])
    
    if not agents:
        print(f"❌ No agents with '{capability}' capability found")
    else:
        print(f"\n✅ Agents with '{capability}' capability:")
        for agent in agents:
            print(f"  • {agent['name']:<30}")
            print(f"    Capabilities: {', '.join(agent['capabilities'])}")


def get_recommendations(search_system):
    """Get agent recommendations for a task."""
    task = input("\nDescribe your task: ").strip()
    if not task:
        print("❌ Please describe your task")
        return
    
    recommendations = search_system.get_agent_recommendations(task, top_n=5)
    
    if not recommendations:
        print("❌ No recommendations found")
    else:
        print(f"\n✅ Top 5 Recommended Agents for: '{task}'")
        for i, agent in enumerate(recommendations[:5], 1):
            score = agent.get('relevance_score', 0)
            name = agent.get('title', agent.get('name', 'Unknown'))
            desc = agent.get('description', '')[:50]
            print(f"  {i}. {name:<25} | Match: {score:.1%}")
            print(f"     └─ {desc}...")


def web_search_content(search_system):
    """Search the web."""
    print("\n🌐 Web Search Services:")
    print("  1. DuckDuckGo (fast, no API key needed)")
    print("  2. GitHub (repositories)")
    print("  3. Stack Overflow (questions)")
    
    service_choice = input("\nSelect service (1-3): ").strip()
    
    query = input("Enter search query: ").strip()
    if not query:
        print("❌ Please enter a search query")
        return
    
    service_map = {'1': 'duckduckgo', '2': 'github', '3': 'stackoverflow'}
    service = service_map.get(service_choice, 'duckduckgo')
    
    print(f"\n🔍 Searching {service} for '{query}'...")
    results = search_system.search_web(query, service)
    
    if not results:
        print("❌ No results found")
    else:
        print(f"\n✅ Found {len(results)} results:")
        for i, result in enumerate(results[:5], 1):
            print(f"  {i}. {result.get('title', result.get('name', 'N/A'))}")
            print(f"     URL: {result.get('url', 'N/A')}")
            if 'snippet' in result:
                print(f"     {result['snippet'][:60]}...")


def view_statistics(search_system):
    """View system statistics."""
    stats = search_system.get_search_stats()
    
    print("\n" + "="*60)
    print("📊 SYSTEM STATISTICS")
    print("="*60)
    print(f"  Total Agents:          {stats['agents']}")
    print(f"  Semantic Indexing:     {'✅ Active' if stats['semantic_indexed'] else '❌ Inactive'}")
    print(f"  Documents Indexed:     {stats['documents']['total_documents']}")
    print(f"  Total Document Size:   {stats['documents']['total_size_bytes'] / 1024:.1f} KB")
    print(f"  Total Words Indexed:   {stats['documents']['total_words']:,}")
    
    all_agents = search_system.registry.get_all_agents()
    if all_agents:
        print(f"\n  Registered Agents:")
        for agent in all_agents:
            print(f"    • {agent['name']:<30} v{agent['version']}")


def register_agent(search_system):
    """Register a new agent."""
    print("\n" + "="*60)
    print("➕ REGISTER NEW AGENT")
    print("="*60)
    
    agent_id = input("Agent ID (unique): ").strip()
    name = input("Agent Name: ").strip()
    description = input("Description: ").strip()
    capabilities = input("Capabilities (comma-separated): ").strip().split(',')
    tags = input("Tags (comma-separated): ").strip().split(',')
    version = input("Version [1.0.0]: ").strip() or "1.0.0"
    author = input("Author: ").strip()
    
    agent = {
        'id': agent_id,
        'name': name,
        'description': description,
        'capabilities': [c.strip() for c in capabilities],
        'tags': [t.strip() for t in tags],
        'version': version,
        'author': author
    }
    
    if search_system.register_and_index_agent(agent):
        print(f"\n✅ Agent '{name}' registered successfully!")
    else:
        print(f"\n❌ Failed to register agent '{name}'")


def index_documents(search_system):
    """Index local documents."""
    directory = input("\nEnter directory path to index: ").strip()
    if not directory:
        print("❌ Please enter a directory path")
        return
    
    import os
    if not os.path.isdir(directory):
        print(f"❌ Directory not found: {directory}")
        return
    
    file_types = input("File types to index (comma-separated) [.txt,.md,.py]: ").strip()
    if not file_types:
        file_types = ['.txt', '.md', '.py']
    else:
        file_types = [f if f.startswith('.') else f'.{f}' for f in file_types.split(',')]
    
    print(f"\n📁 Indexing {directory}...")
    count = search_system.documents.index_directory(directory, file_types)
    print(f"✅ Indexed {count} documents")


def main():
    """Main interactive loop."""
    search_system = AgentSearchSystem()
    
    print("\n" + "="*60)
    print("🤖 Agent Search System Initialized!")
    print("="*60)
    
    while True:
        print_menu()
        choice = input().strip()
        
        try:
            if choice == '1':
                run_full_demo(search_system)
            elif choice == '2':
                search_agents_keyword(search_system)
            elif choice == '3':
                semantic_search_agents(search_system)
            elif choice == '4':
                search_by_capability(search_system)
            elif choice == '5':
                get_recommendations(search_system)
            elif choice == '6':
                web_search_content(search_system)
            elif choice == '7':
                view_statistics(search_system)
            elif choice == '8':
                register_agent(search_system)
            elif choice == '9':
                index_documents(search_system)
            elif choice == '0':
                print("\n👋 Goodbye!\n")
                break
            else:
                print("❌ Invalid choice. Please try again.")
                continue
            
            input("\n📌 Press Enter to continue...")
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("\n📌 Press Enter to continue...")


if __name__ == "__main__":
    main()
