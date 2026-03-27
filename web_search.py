"""
Web Search Integration - Search external web content
"""
import requests
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
from urllib.parse import urlencode, quote


class WebSearchEngine:
    """Performs web searches and extracts content."""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.timeout = 10
    
    def search_duckduckgo(self, query: str, max_results: int = 10) -> List[Dict]:
        """Search using DuckDuckGo API (privacy-friendly)."""
        results = []
        try:
            # DuckDuckGo HTML search endpoint
            url = "https://duckduckgo.com/html"
            params = {'q': query}
            
            response = requests.get(url, params=params, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            results_divs = soup.find_all('div', class_='result')
            
            for result_div in results_divs[:max_results]:
                try:
                    link = result_div.find('a', class_='result__url')
                    title_elem = result_div.find('a', class_='result__title')
                    snippet_elem = result_div.find('a', class_='result__snippet')
                    
                    if link and title_elem:
                        results.append({
                            'title': title_elem.get_text(strip=True),
                            'url': link.get('href'),
                            'snippet': snippet_elem.get_text(strip=True) if snippet_elem else '',
                            'source': 'duckduckgo'
                        })
                except:
                    continue
        except Exception as e:
            print(f"DuckDuckGo search error: {e}")
        
        return results
    
    def search_google_custom(self, query: str, api_key: Optional[str] = None, 
                            search_engine_id: Optional[str] = None) -> List[Dict]:
        """Search using Google Custom Search API (requires API key)."""
        if not api_key or not search_engine_id:
            print("Google Custom Search requires API key and search engine ID")
            return []
        
        results = []
        try:
            url = "https://www.googleapis.com/customsearch/v1"
            params = {
                'q': query,
                'key': api_key,
                'cx': search_engine_id,
                'num': 10
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            for item in data.get('items', []):
                results.append({
                    'title': item.get('title', ''),
                    'url': item.get('link', ''),
                    'snippet': item.get('snippet', ''),
                    'source': 'google'
                })
        except Exception as e:
            print(f"Google Custom Search error: {e}")
        
        return results
    
    def fetch_page_content(self, url: str, extract_text: bool = True) -> Optional[Dict]:
        """Fetch and parse content from a webpage."""
        try:
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            title = soup.title.string if soup.title else "No title"
            
            if extract_text:
                text = soup.get_text(separator=' ', strip=True)
            else:
                text = None
            
            return {
                'url': url,
                'title': title,
                'text': text,
                'status_code': response.status_code,
                'content_length': len(response.content)
            }
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def search_github(self, query: str, language: Optional[str] = None, 
                     sort: str = "stars") -> List[Dict]:
        """Search GitHub repositories."""
        results = []
        try:
            url = "https://api.github.com/search/repositories"
            
            q = query
            if language:
                q += f" language:{language}"
            
            params = {
                'q': q,
                'sort': sort,
                'per_page': 10
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            for repo in data.get('items', []):
                results.append({
                    'name': repo.get('name', ''),
                    'url': repo.get('html_url', ''),
                    'description': repo.get('description', ''),
                    'stars': repo.get('stargazers_count', 0),
                    'language': repo.get('language', ''),
                    'topics': repo.get('topics', []),
                    'source': 'github'
                })
        except Exception as e:
            print(f"GitHub search error: {e}")
        
        return results
    
    def search_stackoverflow(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search Stack Overflow questions."""
        results = []
        try:
            url = "https://api.stackexchange.com/2.3/search/advanced"
            
            params = {
                'q': query,
                'site': 'stackoverflow',
                'pagesize': max_results,
                'order': 'desc',
                'sort': 'relevance'
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            for item in data.get('items', []):
                results.append({
                    'title': item.get('title', ''),
                    'url': item.get('link', ''),
                    'tags': item.get('tags', []),
                    'score': item.get('score', 0),
                    'answers': item.get('answer_count', 0),
                    'views': item.get('view_count', 0),
                    'source': 'stackoverflow'
                })
        except Exception as e:
            print(f"Stack Overflow search error: {e}")
        
        return results
