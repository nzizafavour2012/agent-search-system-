"""
Web Interface for Agent Search System
"""
from flask import Flask, render_template, request, jsonify
from search_engine import AgentSearchSystem
import json
import os

app = Flask(__name__)
search_system = AgentSearchSystem()

# Ensure templates directory exists
if not os.path.exists('templates'):
    os.makedirs('templates')

@app.route('/')
def home():
    """Home page with search interface."""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def api_search():
    """API endpoint for searching agents."""
    data = request.get_json()
    query = data.get('query', '')
    search_type = data.get('search_type', 'all')
    
    results = search_system.search_agents(query, search_type)
    return jsonify(results)

@app.route('/api/recommend', methods=['POST'])
def api_recommend():
    """API endpoint for task recommendations."""
    data = request.get_json()
    task = data.get('task', '')
    top_n = int(data.get('top_n', 5))
    
    recommendations = search_system.get_agent_recommendations(task, top_n)
    return jsonify({'recommendations': recommendations})

@app.route('/api/web_search', methods=['POST'])
def api_web_search():
    """API endpoint for web search."""
    data = request.get_json()
    query = data.get('query', '')
    service = data.get('service', 'duckduckgo')
    
    results = search_system.search_web(query, service)
    return jsonify({'results': results})

@app.route('/api/register', methods=['POST'])
def api_register():
    """API endpoint for registering agents."""
    data = request.get_json()
    
    agent = {
        'id': data.get('id'),
        'name': data.get('name'),
        'description': data.get('description'),
        'capabilities': data.get('capabilities', []),
        'tags': data.get('tags', []),
        'version': data.get('version', '1.0.0'),
        'author': data.get('author', 'Web User')
    }
    
    success = search_system.register_and_index_agent(agent)
    return jsonify({'success': success})

@app.route('/api/stats', methods=['GET'])
def api_stats():
    """API endpoint for system statistics."""
    stats = search_system.get_search_stats()
    return jsonify(stats)

@app.route('/api/agents', methods=['GET'])
def api_agents():
    """API endpoint to get all agents."""
    agents = search_system.registry.get_all_agents()
    return jsonify({'agents': agents})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
