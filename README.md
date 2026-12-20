<div align="center">

<img src="assets/banner.svg" alt="Weather MCP, PDF analyzer and LLM demo" width="100%"/>

![Python](https://img.shields.io/badge/Python-3.10%2B-0284c7?style=flat-square&logo=python&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-FastMCP-0c4a6e?style=flat-square)
![OpenWeather](https://img.shields.io/badge/API-OpenWeather-0ea5e9?style=flat-square)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI-ca8a04?style=flat-square&logo=openai&logoColor=white)

</div>

Three small tools built for the Lynq round-2 task:

| Tool | File | What it does |
|---|---|---|
| 🌦️ **Weather MCP server** | `weather_mcp.py` | Exposes a `get_weather(city)` tool over the Model Context Protocol, backed by the OpenWeather API |
| 💬 **Weather chat client** | `client_agent.py` | Interactive chat that finds the city in your question and calls the MCP tool |
| 📄 **PDF analyzer** | `pdf_reader.py` | Page count, metadata, keyword search, text stats, character frequency and instructor mentions |
| 🤖 **LLM call** | `llm_call.py` | Minimal OpenAI chat completion |

## How the weather tool works

```mermaid
sequenceDiagram
    participant U as You
    participant C as client_agent.py
    participant S as weather_mcp.py (MCP server)
    participant W as OpenWeather API
    U->>C: "Is it raining in Hyderabad today?"
    C->>C: extract city → Hyderabad
    C->>S: call_tool("get_weather", {city})
    S->>W: GET /data/2.5/weather?q=Hyderabad
    W-->>S: JSON
    S-->>C: "clear sky, 30°C in Hyderabad"
    C-->>U: AI: According to the weather API, it's clear sky, 30°C in Hyderabad.
```

## Setup

```bash
git clone https://github.com/theadarshbalaji/Lynq_Round2Task.git
cd Lynq_Round2Task
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# API keys come from the environment (see .env.example), never from the code
export OPENWEATHER_API_KEY=your_openweather_key
export OPENAI_API_KEY=your_openai_key
```

## Usage

**Weather chat.** Start the server, then the client in a second terminal:

```bash
python weather_mcp.py        # serves http://127.0.0.1:8000/mcp
python client_agent.py
```

```
You: What's the temperature in Delhi?
AI: According to the weather API, it's haze, 28°C in Delhi.
You: exit
Goodbye!
```

The client recognises Hyderabad, Delhi, Chennai, Bangalore, Mumbai, Kolkata and Pune.

**PDF analyzer**

```bash
python pdf_reader.py timetable.pdf     # defaults to timetable.pdf
```

```
PDF Analysis Report
Total pages: 12
Keyword 'CS F111' found on page(s): [2, 5, 7]
Total words: 7234
...
```

**LLM call**

```bash
python llm_call.py
# LLM Response: The capital of Japan is Tokyo.
```
