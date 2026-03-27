"""
Main Search Engine - Unified agent search interface
"""
from typing import List, Dict, Optional, Any
from agent_registry import AgentRegistry
from semantic_search import SemanticSearchEngine
from web_search import WebSearchEngine
from document_indexer import DocumentIndexer


class AgentSearchSystem:
    """Unified search system for agents with multiple search backends."""
    
    def __init__(self, 
                 registry_db: str = "agents.db",
                 document_db: str = "documents.db"):
        self.registry = AgentRegistry(registry_db)
        self.semantic = SemanticSearchEngine()
        self.web = WebSearchEngine()
        self.documents = DocumentIndexer(document_db)
        self._indexed_agents = False
    
    def index_agents_semantically(self):
        """Index all registered agents for semantic search."""
        agents = self.registry.get_all_agents()
        
        documents = []
        for agent in agents:
            documents.append({
                'id': agent['id'],
                'title': agent['name'],
                'content': f"{agent['name']} {agent['description']} {' '.join(agent['tags'])} {' '.join(agent['capabilities'])}",
                'metadata': agent
            })
        
        self.semantic.index_documents(documents)
        self._indexed_agents = True
    
    def search_agents(self, query: str, search_type: str = "all") -> Dict[str, List]:
        """
        Search agents using multiple methods.
        
        Args:
            query: Search query
            search_type: 'registry' (by name/tags), 'semantic' (by meaning), 
                        'capability' (by capability), or 'all'
        
        Returns:
            Dictionary with results from each search type
        """
        results = {}
        
        if search_type in ['registry', 'all']:
            results['registry'] = self.registry.search_agents(query)
        
        if search_type in ['semantic', 'all']:
            if not self._indexed_agents:
                self.index_agents_semantically()
            semantic_results = self.semantic.search_with_details(query, top_k=10)
            results['semantic'] = semantic_results
        
        if search_type in ['capability', 'all']:
            results['capability'] = self.registry.get_agent_by_capability(query)
        
        return results
    
    def search_web(self, query: str, service: str = "duckduckgo") -> List[Dict]:
        """
        Search the web for information.
        
        Args:
            query: Search query
            service: 'duckduckgo', 'google', 'github', or 'stackoverflow'
        
        Returns:
            List of search results
        """
        if service == "duckduckgo":
            return self.web.search_duckduckgo(query)
        elif service == "github":
            return self.web.search_github(query)
        elif service == "stackoverflow":
            return self.web.search_stackoverflow(query)
        elif service == "google":
            # Requires API key
            return self.web.search_google_custom(query)
        else:
            return []
    
    def search_documents(self, query: str, directory: Optional[str] = None, 
                        file_types: Optional[List[str]] = None) -> List[Dict]:
        """
        Search indexed documents.
        
        Args:
            query: Search query
            directory: Optional directory to index first
            file_types: Optional file types to search
        
        Returns:
            List of matching documents
        """
        if directory:
            self.documents.index_directory(directory, file_types)
        
        return self.documents.search_documents(query, file_types)
    
    def composite_search(self, query: str, 
                        include_agents: bool = True,
                        include_web: bool = True,
                        include_documents: bool = False,
                        document_dir: Optional[str] = None) -> Dict[str, Any]:
        """
        Perform comprehensive search across all sources.
        
        Args:
            query: Search query
            include_agents: Search agent registry
            include_web: Search the web
            include_documents: Search local documents
            document_dir: Directory to index if searching documents
        
        Returns:
            Comprehensive search results
        """
        results = {
            'query': query,
            'agents': [],
            'web': [],
            'documents': [],
            'summary': {}
        }
        
        if include_agents:
            agent_results = self.search_agents(query, "all")
            results['agents'] = agent_results
            results['summary']['agents_found'] = sum(len(v) for v in agent_results.values())
        
        if include_web:
            web_results = self.web.search_duckduckgo(query)
            results['web'] = web_results
            results['summary']['web_results'] = len(web_results)
        
        if include_documents:
            doc_results = self.search_documents(query, document_dir)
            results['documents'] = doc_results
            results['summary']['documents_found'] = len(doc_results)
        
        return results
    
    def get_agent_recommendations(self, task: str, top_n: int = 5) -> List[Dict]:
        """Get agents recommended for a specific task."""
        if not self._indexed_agents:
            self.index_agents_semantically()
        
        semantic_results = self.semantic.search_with_details(task, top_k=top_n)
        return semantic_results
    
    def register_and_index_agent(self, agent_data: Dict[str, Any]) -> bool:
        """Register a new agent and update semantic index."""
        success = self.registry.register_agent(agent_data)
        if success:
            self._indexed_agents = False  # Force re-indexing
        return success
    
    def get_search_stats(self) -> Dict:
        """Get statistics about indexed content."""
        return {
            'agents': len(self.registry.get_all_agents()),
            'documents': self.documents.get_index_stats(),
            'semantic_indexed': self._indexed_agents
        }
    
    def export_search_results(self, results: Dict, format: str = "json") -> str:
        """Export search results in specified format."""
        import json
        
        if format == "json":
            return json.dumps(results, indent=2, default=str)
        elif format == "csv":
            # Simple CSV export for agents
            import csv
            import io
            
            output = io.StringIO()
            if 'agents' in results and isinstance(results['agents'], dict):
                all_agents = []
                for agent_list in results['agents'].values():
                    all_agents.extend(agent_list)
                
                if all_agents:
                    writer = csv.DictWriter(output, fieldnames=all_agents[0].keys())
                    writer.writeheader()
                    writer.writerows(all_agents)
            return output.getvalue()
        
        return ""
