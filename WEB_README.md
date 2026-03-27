# 🌐 Agent Search System - Web Interface

## How to Run in Browser

### **Quick Start (3 Steps)**

#### **Step 1: Install Dependencies**
```bash
pip install flask==2.3.0
# or install all at once:
pip install -r requirements.txt
```

#### **Step 2: Run Web Server**
```bash
python run_web.py
# or directly:
python web_app.py
```

#### **Step 3: Open Browser**
Navigate to: **http://localhost:5000**

---

## 🎯 **What You'll See**

### **Modern Web Interface with:**
- **📱 Responsive Design** - Works on desktop, tablet, mobile
- **🎨 Beautiful UI** - Gradient backgrounds, cards, animations
- **⚡ Fast Search** - Real-time results with loading indicators
- **📊 Interactive Tabs** - 5 main sections

---

## 🏗️ **Web Interface Features**

### **1. 🔍 Search Agents Tab**
- **Registry Search**: Find by exact name/tags
- **Semantic Search**: Find by meaning (AI-powered)
- **Capability Search**: Find agents that can do specific tasks
- **Show All Agents**: Browse entire registry

### **2. 💡 Recommendations Tab**
- **Task Description**: "I need to analyze customer data"
- **Smart Matching**: Gets best agents for your task
- **Relevance Scores**: Shows how well each agent matches
- **Top N Results**: Choose 3, 5, or 10 recommendations

### **3. 🌐 Web Search Tab**
- **DuckDuckGo**: Privacy-focused web search
- **GitHub**: Find repositories and code
- **Stack Overflow**: Technical questions and answers
- **Real-time Results**: Live web data

### **4. ➕ Register Agent Tab**
- **Easy Form**: Fill in agent details
- **Auto-registration**: Adds to database instantly
- **Validation**: Checks required fields
- **Success Feedback**: Confirms registration

### **5. 📊 Statistics Tab**
- **Agent Count**: Total registered agents
- **Documents Indexed**: Local file search stats
- **Semantic Status**: AI search readiness
- **Real-time Updates**: Refresh for latest data

---

## 🎨 **Interface Screenshots**

### **Main Dashboard:**
```
╔══════════════════════════════════════════════════════════════╗
║          🤖 AGENT SEARCH SYSTEM - WEB INTERFACE              ║
╚══════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────┐
│ 🔍 Search Agents  💡 Recommendations  🌐 Web Search          │
│ ➕ Register Agent  📊 Statistics                              │
└─────────────────────────────────────────────────────────────┘

Search: [data analysis] [Registry ▼] [🔍 Search]

Results:
┌─────────────────────────────────────────────────────────────┐
│ 📊 Data Analyzer v1.0.0                                      │
│ Analyzes data and generates insights...                     │
│ Capabilities: data_analysis, visualization, reporting       │
│ Tags: analytics, data, statistics                           │
└─────────────────────────────────────────────────────────────┘
```

### **Recommendations:**
```
Task: "I need to process CSV files and generate reports"

Recommendations:
1. 📈 Data Analyzer        [████████░░] 85.2% match
   └─ Analyzes data and generates insights from CSV files

2. 📋 Document Processor   [██████░░░░] 62.1% match
   └─ Processes documents, extracts text, creates summaries

3. 🔧 Code Helper          [░░░░░░░░░░] 0.0% match
   └─ Generates code snippets and helps with programming
```

---

## 🚀 **Running Instructions**

### **Method 1: Easy Launcher**
```bash
python run_web.py
```
- Auto-installs Flask if needed
- Checks all dependencies
- Starts server automatically

### **Method 2: Direct Run**
```bash
python web_app.py
```
- Assumes Flask is installed
- Starts immediately

### **Method 3: Manual**
```bash
# Install Flask
pip install flask

# Run server
python web_app.py

# Open browser to http://localhost:5000
```

---

## 📁 **Files Created**

```
agent/
├── web_app.py              🌐 Flask web server (120+ lines)
├── run_web.py              🚀 Easy launcher script
├── templates/
│   └── index.html          🎨 Modern web interface (400+ lines)
├── requirements.txt        📦 Updated with Flask
└── [existing files...]
```

---

## ⚙️ **Configuration**

### **Server Settings** (in `web_app.py`)
```python
app.run(
    debug=True,           # Development mode
    host='0.0.0.0',       # Accessible from network
    port=5000            # Default port
)
```

### **Change Port** (if 5000 is busy)
```python
# In web_app.py, change:
app.run(debug=True, host='0.0.0.0', port=8080)  # Use port 8080
# Then visit: http://localhost:8080
```

---

## 🔧 **Technical Details**

### **Backend (Flask)**
- **REST API**: 6 endpoints (`/api/search`, `/api/recommend`, etc.)
- **JSON Communication**: Frontend ↔ Backend
- **Error Handling**: Graceful failure with user feedback
- **CORS Ready**: Can be accessed from other domains

### **Frontend (HTML/CSS/JS)**
- **Bootstrap 5**: Responsive design framework
- **Font Awesome**: Beautiful icons
- **Vanilla JS**: No heavy frameworks needed
- **Real-time Updates**: Dynamic content loading

### **Database**
- **SQLite**: Same as CLI version
- **Persistent**: Data survives server restarts
- **Concurrent**: Multiple users can access

---

## 🌟 **Advanced Features**

### **Real-time Search**
- Type and see results instantly
- Loading indicators during search
- Error handling with user feedback

### **Responsive Design**
- **Desktop**: Full layout with sidebars
- **Tablet**: Optimized spacing
- **Mobile**: Stacked layout, touch-friendly

### **Visual Feedback**
- **Progress Bars**: Relevance scores as bars
- **Color Coding**: Green for matches, red for errors
- **Animations**: Smooth transitions and hover effects

### **Data Export**
- **JSON Export**: Via API endpoints
- **CSV Ready**: Backend supports CSV format
- **API Access**: Programmatic access to all data

---

## 🔍 **API Endpoints**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Main web interface |
| `/api/search` | POST | Search agents |
| `/api/recommend` | POST | Get recommendations |
| `/api/web_search` | POST | Web search |
| `/api/register` | POST | Register new agent |
| `/api/stats` | GET | System statistics |
| `/api/agents` | GET | List all agents |

---

## 🚨 **Troubleshooting**

### **Port Already in Use**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Or change port in web_app.py
```

### **Flask Not Found**
```bash
pip install flask
# or
python -m pip install flask
```

### **Browser Shows Nothing**
- Check console for errors (F12)
- Ensure server is running
- Try different browser
- Check firewall/antivirus

### **Database Errors**
```bash
# Delete old databases
del agents.db documents.db

# Restart server
python web_app.py
```

---

## 🎯 **Next Steps**

1. **Run the web interface**: `python run_web.py`
2. **Register some agents** using the web form
3. **Try different search types**
4. **Get task recommendations**
5. **Explore web search features**

---

## 💡 **Customization Ideas**

### **Add More Search Engines**
```python
# In web_app.py, add to api_web_search()
elif service == "bing":
    results = search_system.search_web(query, service="bing")
```

### **Add User Authentication**
```python
# Add login system
@app.route('/login')
def login():
    return render_template('login.html')
```

### **Add Agent Categories**
```python
# Add category filtering
@app.route('/api/categories')
def get_categories():
    return jsonify(['AI', 'Data', 'Web', 'DevOps'])
```

### **Add Charts/Dashboard**
```python
# Add Chart.js for visualizations
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

---

## 🎉 **Enjoy Your Web Interface!**

The Agent Search System is now accessible through a beautiful, modern web interface. You can search, register, and discover agents from any device with a web browser!

**Happy searching! 🚀**
