"""
Document Indexer - Index and search local documents
"""
import os
import json
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime
import sqlite3


class DocumentIndexer:
    """Indexes and searches local documents."""
    
    def __init__(self, index_db: str = "documents.db"):
        self.index_db = index_db
        self.init_index()
    
    def init_index(self):
        """Initialize document index database."""
        conn = sqlite3.connect(self.index_db)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                path TEXT UNIQUE NOT NULL,
                title TEXT,
                content TEXT,
                file_type TEXT,
                indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                modified_at TIMESTAMP,
                file_size INTEGER,
                tags TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS document_metadata (
                doc_id TEXT PRIMARY KEY,
                word_count INTEGER,
                sentence_count INTEGER,
                keyword_density TEXT,
                language TEXT DEFAULT 'english',
                FOREIGN KEY (doc_id) REFERENCES documents(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def index_directory(self, directory: str, file_types: Optional[List[str]] = None, 
                       recursive: bool = True) -> int:
        """Index all documents in a directory."""
        if file_types is None:
            file_types = ['.txt', '.md', '.pdf', '.json', '.py', '.js', '.html']
        
        indexed_count = 0
        path = Path(directory)
        
        pattern = '**/*' if recursive else '*'
        for file_path in path.glob(pattern):
            if file_path.is_file() and file_path.suffix in file_types:
                if self.index_document(str(file_path)):
                    indexed_count += 1
        
        return indexed_count
    
    def index_document(self, file_path: str, tags: Optional[List[str]] = None) -> bool:
        """Index a single document."""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return False
            
            # Read file content
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except UnicodeDecodeError:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            
            doc_id = str(file_path).replace('\\', '/').replace(':', '').replace(' ', '_')
            title = file_path.stem
            file_type = file_path.suffix
            file_size = file_path.stat().st_size
            modified_at = datetime.fromtimestamp(file_path.stat().st_mtime)
            
            conn = sqlite3.connect(self.index_db)
            cursor = conn.cursor()
            
            # Insert or replace document
            cursor.execute('''
                INSERT OR REPLACE INTO documents 
                (id, path, title, content, file_type, modified_at, file_size, tags)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                doc_id,
                str(file_path),
                title,
                content,
                file_type,
                modified_at,
                file_size,
                json.dumps(tags or [])
            ))
            
            # Calculate and store metadata
            word_count = len(content.split())
            sentence_count = len(content.split('.'))
            
            cursor.execute('''
                INSERT OR REPLACE INTO document_metadata 
                (doc_id, word_count, sentence_count)
                VALUES (?, ?, ?)
            ''', (doc_id, word_count, sentence_count))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error indexing document {file_path}: {e}")
            return False
    
    def search_documents(self, query: str, file_types: Optional[List[str]] = None) -> List[Dict]:
        """Search indexed documents."""
        conn = sqlite3.connect(self.index_db)
        cursor = conn.cursor()
        
        sql = "SELECT id, path, title, content, file_type FROM documents WHERE 1=1"
        params = []
        
        if query:
            sql += " AND (title LIKE ? OR content LIKE ?)"
            search_term = f"%{query}%"
            params.extend([search_term, search_term])
        
        if file_types:
            placeholders = ','.join(['?' * len(file_types)])
            sql += f" AND file_type IN ({placeholders})"
            params.extend(file_types)
        
        cursor.execute(sql, params)
        results = cursor.fetchall()
        conn.close()
        
        formatted_results = []
        for row in results:
            # Count query occurrences
            content = row[3]
            occurrences = content.lower().count(query.lower())
            
            formatted_results.append({
                'id': row[0],
                'path': row[1],
                'title': row[2],
                'file_type': row[4],
                'occurrences': occurrences,
                'snippet': content[:200] + '...' if content else ''
            })
        
        # Sort by occurrences
        formatted_results.sort(key=lambda x: x['occurrences'], reverse=True)
        return formatted_results
    
    def get_document(self, doc_id: str) -> Optional[Dict]:
        """Retrieve full document content."""
        conn = sqlite3.connect(self.index_db)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT d.id, d.path, d.title, d.content, d.file_type, 
                   m.word_count, m.sentence_count
            FROM documents d
            LEFT JOIN document_metadata m ON d.id = m.doc_id
            WHERE d.id = ?
        ''', (doc_id,))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return {
                'id': result[0],
                'path': result[1],
                'title': result[2],
                'content': result[3],
                'file_type': result[4],
                'word_count': result[5],
                'sentence_count': result[6]
            }
        return None
    
    def delete_document(self, doc_id: str) -> bool:
        """Remove document from index."""
        try:
            conn = sqlite3.connect(self.index_db)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM document_metadata WHERE doc_id = ?", (doc_id,))
            cursor.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting document: {e}")
            return False
    
    def get_index_stats(self) -> Dict:
        """Get indexing statistics."""
        conn = sqlite3.connect(self.index_db)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM documents")
        doc_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(file_size) FROM documents")
        total_size = cursor.fetchone()[0] or 0
        
        cursor.execute("SELECT SUM(word_count) FROM document_metadata")
        total_words = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'total_documents': doc_count,
            'total_size_bytes': total_size,
            'total_words': total_words,
            'avg_words_per_doc': total_words // doc_count if doc_count > 0 else 0
        }
