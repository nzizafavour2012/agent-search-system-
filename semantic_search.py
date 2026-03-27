"""
Semantic Search Engine - Understands meaning and context
"""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Tuple, Dict


class SemanticSearchEngine:
    """Performs semantic search using TF-IDF and cosine similarity."""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            min_df=1,
            max_df=0.95,
            stop_words='english',
            lowercase=True,
            ngram_range=(1, 2)
        )
        self.documents = []
        self.document_vectors = None
        self.fitted = False
    
    def index_documents(self, documents: List[Dict[str, str]]):
        """Index documents for semantic search."""
        self.documents = documents
        texts = [doc.get('content', '') + " " + doc.get('title', '') for doc in documents]
        self.document_vectors = self.vectorizer.fit_transform(texts)
        self.fitted = True
    
    def search(self, query: str, top_k: int = 5, threshold: float = 0.0) -> List[Tuple[int, float]]:
        """Search documents semantically and return ranked results."""
        if not self.fitted or not self.documents:
            return []
        
        query_vector = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self.document_vectors)[0]
        
        # Get top-k results above threshold
        results = []
        for idx, score in enumerate(similarities):
            if score >= threshold:
                results.append((idx, float(score)))
        
        # Sort by similarity score descending
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    def search_with_details(self, query: str, top_k: int = 5) -> List[Dict]:
        """Search and return full document details with scores."""
        results = self.search(query, top_k)
        detailed_results = []
        
        for idx, score in results:
            doc = self.documents[idx].copy()
            doc['relevance_score'] = score
            detailed_results.append(doc)
        
        return detailed_results
    
    def similarity_score(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts."""
        if not self.fitted:
            # Temporary vectorizer for comparison
            temp_vectorizer = TfidfVectorizer()
            vectors = temp_vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
            return float(similarity)
        
        vector1 = self.vectorizer.transform([text1])
        vector2 = self.vectorizer.transform([text2])
        similarity = cosine_similarity(vector1, vector2)[0][0]
        return float(similarity)
    
    def get_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """Extract top keywords from text."""
        if not self.fitted:
            vectorizer = TfidfVectorizer(max_features=top_n, stop_words='english')
            vectorizer.fit_transform([text])
            return vectorizer.get_feature_names_out().tolist()
        
        vector = self.vectorizer.transform([text])
        feature_names = self.vectorizer.get_feature_names_out()
        scores = vector.toarray()[0]
        top_indices = np.argsort(scores)[-top_n:][::-1]
        
        return [feature_names[i] for i in top_indices if scores[i] > 0]
    
    def cluster_documents(self, n_clusters: int = 3) -> Dict[int, List[int]]:
        """Cluster documents based on similarity."""
        try:
            from sklearn.cluster import KMeans
            
            if not self.fitted or len(self.documents) < n_clusters:
                return {}
            
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            labels = kmeans.fit_predict(self.document_vectors)
            
            clusters = {}
            for idx, label in enumerate(labels):
                if label not in clusters:
                    clusters[label] = []
                clusters[label].append(idx)
            
            return clusters
        except Exception as e:
            print(f"Error clustering documents: {e}")
            return {}
