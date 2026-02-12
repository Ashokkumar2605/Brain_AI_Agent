# Brain AI Agent — FastAPI Backend

## Overview

This project implements the backend “brain” of a simple AI agent using FastAPI.

The agent receives a natural language prompt, analyzes intent using a rule-based router, and routes the request to internal tools.

Supported tools:

* Calculator — evaluates math expressions
* Memory — stores and retrieves key-value data using SQLite

The system demonstrates how an AI-style backend determines what action to take based on user intent.

## Features

* Natural language prompt routing
* Rule-based intent detection
* Entity extraction from sentences
* Calculator evaluation tool
* Persistent memory storage
* Structured API responses


## Technologies Used

* Python 3.13
* FastAPI
* Pydantic
* SQLite3
* LangChain-style tool abstraction


## Agent Router Logic

The router acts as the decision layer:

1. Detects user intent
2. Extracts required input
3. Selects the appropriate tool
4. Executes the tool and returns structured output

### Example Prompts

| Prompt                           | Tool        |
| -------------------------------- | ----------- |
| What is 10 plus 5?               | Calculator  |
| Remember my cat’s name is Fluffy | Memory Save |
| What is my cat’s name?           | Memory Read |


## Calculator Tool

File: `tools/calculator.py`

* Accepts math expressions as strings
* Uses Python `eval()` with restricted globals
* Prevents unsafe execution

Example restriction:

```
allowed_globals = {"__builtins__": None}
```


## Memory Tool

File: `tools/memory.py`

* Saves and retrieves key-value data from SQLite
* Database table is created automatically at startup

Schema:

```
memory(id, key, value)
```

## Tool Abstraction

Tools are wrapped in `langchain_tools.py` to simulate agent-style modular execution.


## API Endpoint

### POST `/agent/query`

Request:

{
  "prompt": "What is 5 plus 10?"
}

Response includes:

* original prompt
* selected tool
* processed input
* tool result

## Running the Project

Install dependencies:

```
pip install -r requirements.txt
```

Start the server:

```
uvicorn main:app --reload
```

Open API documentation:

```
http://127.0.0.1:8000/docs
```


## Example Queries

* What is 20 divided by 5?
* Remember my favorite color is blue
* What is my favorite color?

## Project Structure

```
Brain_AI_Agent/
│
├── main.py              → FastAPI app entry
├── router.py            → Agent decision logic
├── models.py            → Request/response schemas
├── database.py          → SQLite initialization
│
├── tools/
│   ├── calculator.py    → Math tool
│   └── memory.py        → Memory CRUD tool
│
├── langchain_tools.py   → Tool abstraction
├── requirements.txt
└── memory.db
```

## Purpose

This project demonstrates:

* FastAPI backend architecture
* Rule-based agent reasoning
* Tool routing design
* Secure expression evaluation
* Database persistence
