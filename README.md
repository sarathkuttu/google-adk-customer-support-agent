# 🤖 Google ADK Customer Support Agent

> **A Multi-Agent Customer Support Assistant built using Google Agent Development Kit (ADK), Gemini 2.5 Flash, and Custom Function Tools.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Google ADK](https://img.shields.io/badge/Google-ADK-green)
![Gemini](https://img.shields.io/badge/LLM-Gemini%202.5%20Flash-orange)
![Agents](https://img.shields.io/badge/Multi-Agent-AI-purple)

---

# 📖 Overview

This project demonstrates how to build a Multi-Agent AI application using Google's Agent Development Kit (ADK).

The application simulates a Customer Support workflow where:

* A Support Agent attempts to answer customer questions using a custom FAQ Tool.
* If an answer cannot be found, an Escalation Agent provides a professional escalation response.

The project is intended for learning, experimentation, and portfolio demonstration.

---

# 🏗️ Solution Architecture

```text
                Customer Question
                       │
                       ▼
             CustomerSupportWorkflow
                       │
          ┌────────────┴────────────┐
          ▼                         ▼
    Support Agent          Escalation Agent
          │
          ▼
      FAQ Tool
          │
          ▼
     FAQ Response
```

---

# 🤖 Agents

## Support Agent

Responsibilities:

* Receive customer questions
* Invoke the FAQ Tool
* Return FAQ responses
* Escalate unanswered requests

---

## Escalation Agent

Responsibilities:

* Handle unresolved customer requests
* Generate professional escalation responses
* Avoid inventing unsupported information

---

# 🛠️ Function Tool

The project includes a custom Google ADK Function Tool that answers common customer support questions such as:

* Reset Password
* Upgrade Subscription
* Business Hours
* Contact Support
* Cancel Subscription

---

# 📂 Project Structure

```text
GoogleADK/
│
├── customer_support/
│   ├── __init__.py
│   └── agent.py
│
├── agents/
│   ├── __init__.py
│   ├── root_agent.py
│   ├── support_agent.py
│   └── escalation_agent.py
│
├── tools/
│   ├── __init__.py
│   └── faq_tool.py
│
├── screenshots/
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

# 🚀 Features

* Google Agent Development Kit (ADK)
* Gemini 2.5 Flash Integration
* Multi-Agent Workflow
* Sequential Agent Orchestration
* Custom Function Tool
* FAQ Search
* Customer Support Automation
* ADK Web UI

---

# ▶️ Run the Project

## Install dependencies

```bash
pip install -r requirements.txt
```

## Configure environment

Create a `.env` file:

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

## Launch the ADK Web UI

```bash
adk web
```

Then open:

```
http://127.0.0.1:8000/dev-ui
```

---

# 📸 Screenshots

### ADK Web UI

> *(Add screenshot here)*

---

### Customer Support Workflow

> *(Add screenshot here)*

---

### Tool Invocation

> *(Add screenshot here)*

---

# 🎯 Skills Demonstrated

* Google Agent Development Kit (ADK)
* Multi-Agent AI Development
* Gemini API Integration
* Prompt Engineering
* Function Tool Development
* Agent Orchestration
* Python Development
* AI Workflow Design

---

# 📚 Learning Outcomes

This project demonstrates:

* Building AI Agents using Google ADK
* Creating custom tools
* Agent-to-Agent workflows
* Gemini LLM integration
* AI-powered customer support automation

---

# 🔮 Future Enhancements

* Conditional Routing Agent
* Memory Integration
* Human Handoff
* CRM Integration
* Email Notifications
* Streamlit Frontend
* Database-backed FAQ
* Retrieval-Augmented Generation (RAG)

---

# 📄 License

This project is intended for learning, experimentation, and portfolio demonstration.

---

⭐ If you found this project useful, feel free to fork it and build upon it.

Developed using ❤️ with Python, Google ADK, Gemini, and Google AI...
