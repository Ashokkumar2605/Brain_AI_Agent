from fastapi import FastAPI
from database import init_db
from models import AgentRequest
from router import route_prompt

app = FastAPI(title="Brain_AI_Agent")

init_db()

@app.get("/")
def home():
    return {"message": "Agent API running"}


@app.post("/agent/query")
def agent_query(req: AgentRequest):

    tool, tool_input, result = route_prompt(req.prompt)

    return {
        "original_prompt": req.prompt,
        "chosen_tool": tool,
        "tool_input": tool_input,
        "response": result
    }
