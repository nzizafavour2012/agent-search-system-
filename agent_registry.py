"""
Agent Registry - Manages agent database and metadata
"""
import json
import sqlite3
from datetime import datetime
from typing import Dict, List, Optional, Any


class AgentRegistry:
    """Stores and manages agent metadata and capabilities."""
    
    def __init__(self, db_path: str = "agents.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database for agents."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agents (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                description TEXT,
                capabilities TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                tags TEXT,
                version TEXT,
                author TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_metadata (
                agent_id TEXT PRIMARY KEY,
                performance_score REAL,
                reliability_score REAL,
                last_used TIMESTAMP,
                usage_count INTEGER DEFAULT 0,
                FOREIGN KEY (agent_id) REFERENCES agents(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def register_agent(self, agent_data: Dict[str, Any]) -> bool:
        """Register a new agent in the registry."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            capabilities_json = json.dumps(agent_data.get('capabilities', []))
            tags_json = json.dumps(agent_data.get('tags', []))
            
            cursor.execute('''
                INSERT INTO agents (id, name, description, capabilities, tags, version, author)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                agent_data.get('id'),
                agent_data.get('name'),
                agent_data.get('description'),
                capabilities_json,
                tags_json,
                agent_data.get('version', '1.0.0'),
                agent_data.get('author', 'Unknown')
            ))
            
            # Initialize metadata
            cursor.execute('''
                INSERT INTO agent_metadata (agent_id, performance_score, reliability_score)
                VALUES (?, ?, ?)
            ''', (agent_data.get('id'), 0.0, 0.0))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error registering agent: {e}")
            return False
    
    def search_agents(self, query: str = "", filters: Optional[Dict] = None) -> List[Dict]:
        """Search agents by name, description, or tags."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        sql = "SELECT * FROM agents WHERE 1=1"
        params = []
        
        if query:
            sql += " AND (name LIKE ? OR description LIKE ? OR tags LIKE ?)"
            search_term = f"%{query}%"
            params.extend([search_term, search_term, search_term])
        
        if filters:
            if 'version' in filters:
                sql += " AND version = ?"
                params.append(filters['version'])
            if 'author' in filters:
                sql += " AND author = ?"
                params.append(filters['author'])
        
        cursor.execute(sql, params)
        results = cursor.fetchall()
        conn.close()
        
        return self._format_results(results)
    
    def get_agent_by_capability(self, capability: str) -> List[Dict]:
        """Find agents that support a specific capability."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM agents")
        all_agents = cursor.fetchall()
        conn.close()
        
        matching_agents = []
        for agent in all_agents:
            try:
                capabilities = json.loads(agent[3])
                if any(capability.lower() in cap.lower() for cap in capabilities):
                    matching_agents.append(agent)
            except:
                pass
        
        return self._format_results(matching_agents)
    
    def update_agent_metrics(self, agent_id: str, performance: float, reliability: float, used: bool = True):
        """Update agent performance metrics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if used:
            cursor.execute('''
                UPDATE agent_metadata 
                SET usage_count = usage_count + 1, last_used = CURRENT_TIMESTAMP
                WHERE agent_id = ?
            ''', (agent_id,))
        
        cursor.execute('''
            UPDATE agent_metadata 
            SET performance_score = ?, reliability_score = ?
            WHERE agent_id = ?
        ''', (performance, reliability, agent_id))
        
        cursor.execute('''
            UPDATE agents SET updated_at = CURRENT_TIMESTAMP WHERE id = ?
        ''', (agent_id,))
        
        conn.commit()
        conn.close()
    
    def _format_results(self, results) -> List[Dict]:
        """Format database results into dictionaries."""
        formatted = []
        for row in results:
            formatted.append({
                'id': row[0],
                'name': row[1],
                'description': row[2],
                'capabilities': json.loads(row[3]) if row[3] else [],
                'created_at': row[4],
                'updated_at': row[5],
                'tags': json.loads(row[6]) if row[6] else [],
                'version': row[7],
                'author': row[8]
            })
        return formatted
    
    def get_all_agents(self) -> List[Dict]:
        """Retrieve all registered agents."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM agents")
        results = cursor.fetchall()
        conn.close()
        return self._format_results(results)
    
    def delete_agent(self, agent_id: str) -> bool:
        """Remove an agent from registry."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM agent_metadata WHERE agent_id = ?", (agent_id,))
            cursor.execute("DELETE FROM agents WHERE id = ?", (agent_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting agent: {e}")
            return False
