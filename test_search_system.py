"""
Unit Tests for Agent Search System
"""
import unittest
import os
import json
from search_engine import AgentSearchSystem
from agent_registry import AgentRegistry
from semantic_search import SemanticSearchEngine
from document_indexer import DocumentIndexer


class TestAgentRegistry(unittest.TestCase):
    """Test agent registry functionality."""
    
    def setUp(self):
        self.registry = AgentRegistry(":memory:")
    
    def test_register_agent(self):
        """Test agent registration."""
        agent = {
            'id': 'test_001',
            'name': 'Test Agent',
            'description': 'A test agent',
            'capabilities': ['test'],
            'tags': ['test'],
            'version': '1.0.0',
            'author': 'Test'
        }
        result = self.registry.register_agent(agent)
        self.assertTrue(result)
    
    def test_search_agents(self):
        """Test agent search."""
        agent = {
            'id': 'test_002',
            'name': 'Data Processor',
            'description': 'Processes data',
            'capabilities': ['processing'],
            'tags': ['data'],
            'version': '1.0.0',
            'author': 'Test'
        }
        self.registry.register_agent(agent)
        results = self.registry.search_agents("data")
        self.assertTrue(len(results) > 0)
    
    def test_get_agent_by_capability(self):
        """Test capability search."""
        agent = {
            'id': 'test_003',
            'name': 'Analysis Agent',
            'description': 'Analyzes data',
            'capabilities': ['analysis', 'reporting'],
            'tags': ['analytics'],
            'version': '1.0.0',
            'author': 'Test'
        }
        self.registry.register_agent(agent)
        results = self.registry.get_agent_by_capability("analysis")
        self.assertTrue(len(results) > 0)


class TestSemanticSearch(unittest.TestCase):
    """Test semantic search functionality."""
    
    def setUp(self):
        self.semantic = SemanticSearchEngine()
    
    def test_index_documents(self):
        """Test document indexing."""
        docs = [
            {'title': 'Python Guide', 'content': 'Learn Python programming'},
            {'title': 'Java Tutorial', 'content': 'Learn Java programming'},
        ]
        self.semantic.index_documents(docs)
        self.assertTrue(self.semantic.fitted)
    
    def test_search(self):
        """Test semantic search."""
        docs = [
            {'title': 'Python', 'content': 'Python programming language'},
            {'title': 'Java', 'content': 'Java object oriented programming'},
        ]
        self.semantic.index_documents(docs)
        results = self.semantic.search("python code", top_k=1)
        self.assertTrue(len(results) > 0)
    
    def test_similarity_score(self):
        """Test text similarity calculation."""
        score = self.semantic.similarity_score(
            "machine learning model",
            "deep learning neural network"
        )
        self.assertTrue(0 <= score <= 1)
    
    def test_get_keywords(self):
        """Test keyword extraction."""
        text = "python java programming languages"
        keywords = self.semantic.get_keywords(text, top_n=2)
        self.assertTrue(len(keywords) > 0)


class TestDocumentIndexer(unittest.TestCase):
    """Test document indexing."""
    
    def setUp(self):
        self.indexer = DocumentIndexer(":memory:")
    
    def test_search_documents_empty(self):
        """Test search on empty index."""
        results = self.indexer.search_documents("test")
        self.assertEqual(len(results), 0)
    
    def test_get_index_stats(self):
        """Test getting index statistics."""
        stats = self.indexer.get_index_stats()
        self.assertIn('total_documents', stats)
        self.assertEqual(stats['total_documents'], 0)


class TestAgentSearchSystem(unittest.TestCase):
    """Test unified search system."""
    
    def setUp(self):
        # Create temporary database in memory
        self.search = AgentSearchSystem(
            registry_db=":memory:",
            document_db=":memory:"
        )
    
    def test_register_and_index_agent(self):
        """Test agent registration and indexing."""
        agent = {
            'id': 'sys_001',
            'name': 'Search Agent',
            'description': 'Performs searches',
            'capabilities': ['search'],
            'tags': ['search'],
            'version': '1.0.0',
            'author': 'Test'
        }
        result = self.search.register_and_index_agent(agent)
        self.assertTrue(result)
    
    def test_search_agents(self):
        """Test agent search."""
        agent = {
            'id': 'sys_002',
            'name': 'Query Agent',
            'description': 'Queries databases',
            'capabilities': ['database', 'query'],
            'tags': ['db', 'query'],
            'version': '1.0.0',
            'author': 'Test'
        }
        self.search.register_and_index_agent(agent)
        results = self.search.search_agents("database")
        self.assertTrue('registry' in results or 'semantic' in results)
    
    def test_get_agent_recommendations(self):
        """Test agent recommendations."""
        agent = {
            'id': 'sys_003',
            'name': 'ML Agent',
            'description': 'Machine learning model training',
            'capabilities': ['training', 'prediction'],
            'tags': ['ml', 'ai'],
            'version': '1.0.0',
            'author': 'Test'
        }
        self.search.register_and_index_agent(agent)
        recommendations = self.search.get_agent_recommendations("train models", top_n=5)
        self.assertTrue(isinstance(recommendations, list))
    
    def test_composite_search(self):
        """Test composite search."""
        agent = {
            'id': 'sys_004',
            'name': 'Composite Agent',
            'description': 'Does everything',
            'capabilities': ['all'],
            'tags': ['universal'],
            'version': '1.0.0',
            'author': 'Test'
        }
        self.search.register_and_index_agent(agent)
        results = self.search.composite_search(
            query="universal",
            include_agents=True,
            include_web=False,
            include_documents=False
        )
        self.assertIn('query', results)
        self.assertIn('summary', results)
    
    def test_get_search_stats(self):
        """Test getting search statistics."""
        stats = self.search.get_search_stats()
        self.assertIn('agents', stats)
        self.assertIn('documents', stats)
    
    def test_export_results(self):
        """Test result export."""
        results = {'agents': [{'id': '1', 'name': 'Test'}]}
        json_export = self.search.export_search_results(results, format='json')
        self.assertTrue(len(json_export) > 0)
        self.assertIn('Test', json_export)


def run_tests():
    """Run all tests."""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == '__main__':
    run_tests()
