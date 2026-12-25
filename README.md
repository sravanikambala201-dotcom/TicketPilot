# TicketPilot – AI-Powered Order Support Agent

## Overview
TicketPilot is a Python-based AI order support agent that uses Google's Gemini API and function calling to retrieve order information and generate customer-friendly responses.

## Features
- AI-powered order support.
- Gemini function calling.
- Python-based order lookup tool.
- JSON tool schema.
- Handles valid and invalid order IDs.
- Returns customer-friendly responses.

## Technology Stack
- Python 3.12
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## Project Structure
```text
TicketPilot/
├── main.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── venv/
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
```

5. Run the application:

```bash
python main.py
```

## Test Cases

| Order ID | Expected Result |
|---|---|
| A123 | Shipped |
| X999 | Not found |

## Learning Outcomes
- Understanding LLM tool calling.
- Defining JSON function schemas.
- Executing Python functions from model tool calls.
- Passing tool results back to an LLM.
- Building AI-powered applications.