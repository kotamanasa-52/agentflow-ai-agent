
# AgentFlow – AI Agent with Tools & Memory

AgentFlow is an AI-powered assistant built using Python, Flask, and the Google Gemini API. It can understand user requests, perform tasks using Python tools, and store information in persistent memory.

## Features

- **AI-powered conversations:** Interact with an assistant powered by Google Gemini.
- **Tool execution:** Perform mathematical calculations and retrieve the current date and time.
- **Persistent memory:** Save and retrieve information using an SQLite database.
- **Chat history:** Store and access previous conversations.
- **Memory search:** Find previously saved information.
- **Web interface:** Interact with the agent through a Flask-based interface.

## Technologies Used

- Python
- Flask
- Google Gemini API
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

```text
agentflow-ai-agent/
├── app.py
├── agent.py
├── tools.py
├── database.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/kotamanasa-52/agentflow-ai-agent.git
cd agentflow-ai-agent
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
FLASK_SECRET_KEY=your_flask_secret_key
```

Replace the placeholder values with your own credentials. Never share or upload this file.

5. Run the application:

```bash
python app.py
```

6. Open your browser:

```text
http://127.0.0.1:5000
```

## Learning Outcomes

- Understanding AI agents and tool-based workflows.
- Connecting Python applications with LLM APIs.
- Implementing memory and state management.
- Working with SQLite databases.
- Building an interactive AI application using Flask.

## Internship Project

Developed as part of the Generative AI Internship at **Codomax Digital Solutions**.
