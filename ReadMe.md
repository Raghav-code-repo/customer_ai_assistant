# AI Agent Chat Application

A production-grade AI-powered customer service chat application built with **Llama (Ollama)**, **MCP (Model Context Protocol)**, **FastAPI**, and **React**.

## 🎯 Overview

This application demonstrates a modern AI agent architecture that combines:

- **Local LLM inference** using Ollama with Llama models
- **Model Context Protocol (MCP)** for tool integration
- **FastAPI** backend for scalable REST API
- **React** frontend for seamless user interactions

The application showcases how to build intelligent agents that can retrieve real-time data (customer information) and provide context-aware responses to user queries.

---

## 🏗️ Architecture

```
┌─────────────────┐
│   React UI      │
│   (Frontend)    │
└────────┬────────┘
         │ HTTP/REST
         ↓
┌─────────────────────┐
│    FastAPI Server   │
│    (Backend)        │
├─────────────────────┤
│ • LangChain         │
│ • Ollama Client     │
│ • MCP Client        │
└────────┬────────────┘
         │
    ┌────┴─────┐
    ↓          ↓
┌────────┐  ┌──────────────┐
│ Ollama │  │ MCP Server   │
│(Llama) │  │(CustomerDB)  │
└────────┘  └──────────────┘
```

**Flow:**

1. User sends message in React UI
2. FastAPI receives the request
3. Backend initializes AI Agent with context
4. Agent calls MCP Server tools to fetch customer data
5. Llama LLM processes query with fetched context
6. Response streams back to frontend
7. Chat updates in real-time

---

## 🛠️ Tech Stack

### Frontend

- **React** - UI framework
- **JavaScript (ES6+)** - Language
- **CSS3** - Styling
- **Fetch API** - HTTP client

### Backend

- **FastAPI** - High-performance REST API framework
- **Uvicorn** - ASGI server
- **LangChain** - LLM orchestration framework
- **FastMCP** - Model Context Protocol implementation
- **Ollama ChatOllama** - Local LLM interface
- **Python 3.10+** - Runtime

### AI/ML Components

- **Ollama** - Local LLM runtime (Llama models)
- **MCP (Model Context Protocol)** - Tool integration standard
- **LangChain Agents** - Agentic reasoning

---

## 📋 Prerequisites

### System Requirements

- **OS:** Windows, macOS, or Linux
- **RAM:** Minimum 8GB (16GB+ recommended for Ollama)
- **Disk:** 10GB+ for Ollama models

### Software Requirements

- **Python 3.10+** - [Download](https://www.python.org/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **Ollama** - [Download](https://ollama.com/)
- **Git** - [Download](https://git-scm.com/)

---

## 🚀 Installation

### 1. Clone/Setup Project

```bash
cd d:\demomcp
```

### 2. Setup Ollama

```bash
# Download and install Ollama from https://ollama.com/
# After installation, pull the Llama model:
ollama pull llama2
# Or for smaller model:
ollama pull neural-chat
```

### 3. Setup Backend (FastAPI)

```bash
# Create and activate virtual environment
python -m venv myvenv
myvenv\Scripts\activate      # Windows
# source myvenv/bin/activate # macOS/Linux

# Install dependencies
pip install -r requirement.txt

# Start FastAPI server
python backend/app.py
# Server runs on http://localhost:8000
```

### 4. Setup Frontend (React)

```bash
# In a new terminal
cd frontend

# Install dependencies
npm install

# Start development server
npm start
# App opens at http://localhost:3000
```

### 5. Verify Ollama is Running

```bash
# Check if Ollama service is running
curl http://localhost:11434/api/tags

# Should return available models
```

---

## 🔧 Configuration

### Backend Configuration (app.py)

**Environment Variables (Optional):**

```python
OLLAMA_HOST=http://localhost:11434  # Default: localhost
MODEL_NAME=llama2                    # Default model to use
```

**CORS Settings:**

```python
# Currently configured for:
- Frontend: http://localhost:3000
- Add more origins in app.py if needed
```

**Ollama Model Selection:**

```python
# In backend/app.py, modify:
chat = ChatOllama(model="neural-chat")  # Change to your preferred model
```

### Frontend Configuration (App.js)

**API Endpoint:**

```javascript
const API_URL = "http://localhost:8000"; // Change if backend runs elsewhere
```

---

## 📂 Project Structure

```
demomcp/
│
├── backend/
│   ├── app.py                  # FastAPI main application
│   └── __pycache__/           # Python cache
│
├── frontend/
│   ├── src/
│   │   ├── App.js            # Main React component (chat UI)
│   │   ├── App.css           # Styling
│   │   ├── index.js          # React entry point
│   │   └── setupTests.js     # Test configuration
│   ├── public/               # Static assets
│   ├── package.json          # npm dependencies
│   └── README.md             # Frontend documentation
│
├── mcp_server.py              # MCP Server (customer database tools)
├── agent.py                   # Agent implementation
├── agentmcp.py               # MCP Agent integration
├── mymcpserver.py            # Additional MCP config
├── test.py                    # Testing
│
├── requirement.txt            # Python dependencies
├── myvenv/                    # Virtual environment
└── README.md                  # This file
```

---

## ✨ Features

### AI Agent Capabilities

- ✅ **Context-Aware Responses** - Retrieves customer data via MCP tools
- ✅ **Natural Language Processing** - Understands complex queries
- ✅ **Real-Time Streaming** - Live chat responses
- ✅ **Multi-Record Display** - Shows all matching records with line breaks
- ✅ **Chat History** - Maintains conversation context
- ✅ **Error Handling** - Graceful fallbacks

### MCP Tools Available

- `get_customer(customer_id)` - Retrieve single customer details
- `list_customers()` - Get all customers with their plans and status

### Sample Queries

- "Show me all customers"
- "Who is customer 101?"
- "List customers on premium plan"
- "Which customers are active?"

---

## 🔌 API Endpoints

### FastAPI Backend

#### Chat Endpoint

```
POST /chat
Content-Type: application/json

Request:
{
  "message": "Show me list of customers"
}

Response (Streaming):
data: Customer 101: Ravi Kumar is on the Premium plan and is currently Active.
data: Customer 102: Anita Sharma is on the Basic plan and is currently Inactive.
data: Customer 103: Priya Patel is on the Premium plan and is currently Active.
data: [DONE]
```

#### Health Check

```
GET /
Response: {"message": "OK"}
```

---

## 🎮 Usage Guide

### Starting the Application

**Terminal 1 - Ollama:**

```bash
ollama serve  # Keep running
```

**Terminal 2 - Backend:**

```bash
cd demomcp
myvenv\Scripts\activate
python backend/app.py
```

**Terminal 3 - Frontend:**

```bash
cd demomcp/frontend
npm start
```

### Using the Chat

1. Open http://localhost:3000 in your browser
2. Type a customer query (e.g., "Show me all customers")
3. Press `Enter` or click send button
4. View AI-generated response with data
5. Use `↑ ↓` keys to navigate message history
6. Press `Shift+Enter` for multi-line messages

---

## 🔧 Troubleshooting

### Issue: "Unable to reach the server"

**Solution:**

- Verify FastAPI is running: `http://localhost:8000`
- Check CORS settings in app.py
- Ensure port 8000 is not blocked by firewall

### Issue: "Ollama connection refused"

**Solution:**

- Start Ollama: Run Ollama application or `ollama serve`
- Check if running on port 11434: `curl http://localhost:11434/api/tags`
- Verify Ollama host in app.py

### Issue: "Model not found"

**Solution:**

```bash
ollama pull llama2
ollama list  # Verify installed models
```

### Issue: Records showing without line breaks

**Solution:**

- Updated `App.js` streaming handler to preserve newlines
- Ensures each record displays on separate lines

---

## 🧪 Testing

### Backend Tests

```bash
python test.py
```

### API Testing

```bash
# Test chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"Show me all customers\"}"

# Test MCP tools directly
python mcp_server.py
```

---

## 🚀 Production Deployment

### Docker Support (Optional)

Create `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt

COPY backend/ .
CMD ["python", "app.py"]
```

Build and run:

```bash
docker build -t demomcp-backend .
docker run -p 8000:8000 demomcp-backend
```

### Performance Optimization

- Use `gunicorn` instead of uvicorn for production
- Implement request caching for frequently asked queries
- Use model quantization in Ollama for faster inference
- Deploy React frontend to CDN (Netlify, Vercel)

---

## 📈 Scaling Considerations

1. **Backend Scaling:**
   - Use load balancer (Nginx)
   - Deploy multiple FastAPI instances
   - Implement Redis for caching

2. **Database:**
   - Replace in-memory customer data with PostgreSQL/MongoDB
   - Implement connection pooling

3. **LLM Optimization:**
   - Use smaller models (neural-chat, mistral) for faster inference
   - Implement prompt caching
   - Consider GPU acceleration for Ollama

4. **Frontend:**
   - Implement lazy loading for chat history
   - Use React.memo for performance
   - Compress assets for faster loading

---

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m "Add your feature"`
3. Push branch: `git push origin feature/your-feature`
4. Open Pull Request

---

## 📝 License

This project is open source. Modify as needed for your use case.

---

## 📧 Support & Documentation

- **Ollama Docs:** https://ollama.com/
- **MCP Spec:** https://modelcontextprotocol.io/
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **React Docs:** https://react.dev/

---

## 🎓 Learning Resources

- [Building AI Agents with LangChain](https://docs.langchain.com/)
- [FastAPI Best Practices](https://fastapi.tiangolo.com/)
- [Model Context Protocol Guide](https://modelcontextprotocol.io/)
- [Ollama Tutorial](https://github.com/ollama/ollama)

---

**Last Updated:** March 2026  
**Version:** 1.0.0 Beta
