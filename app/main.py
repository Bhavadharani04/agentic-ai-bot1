# app/main.py

from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
import traceback
import re

# Import your agents
from app.agents.weather_agent import get_weather, is_weather_good
from app.agents.meeting_agent import schedule_meeting
from app.agents.document_agent import answer_from_document
from app.agents.db_query_agent import query_db

app = FastAPI(title="Agentic AI Bot")

# -----------------------
# Error handler (shows detailed errors)
# -----------------------
@app.exception_handler(Exception)
async def exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": str(exc), "trace": traceback.format_exc()},
    )

# -----------------------
# Weather endpoint
# -----------------------
@app.get("/weather")
def weather(city: str = Query(..., description="Enter city name")):
    return {"weather": get_weather(city)}

# -----------------------
# Schedule meeting endpoint
# -----------------------
@app.get("/schedule_meeting")
def meeting(
    city: str = Query(..., description="City for checking weather"),
    date: str = Query(..., description="Meeting date YYYY-MM-DD"),
    name: str = Query(..., description="Meeting name"),
):
    result = schedule_meeting(city, date, name)
    return {"result": result}

# -----------------------
# Document QA endpoint
# -----------------------
@app.get("/document_qa")
def document_qa(
    question: str = Query(..., description="Your question"),
    document: str = Query(..., description="Document text"),
):
    answer = answer_from_document(question, document)
    return {"answer": answer}

# -----------------------
# Query meetings endpoint
# -----------------------
@app.get("/query_meetings")
def query_meetings(nl_query: str = Query(..., description="Natural language query")):
    """
    Simple natural language to SQL mapping demo
    Examples:
    - "Show all meetings"
    - "Show meetings on 2026-01-04"
    """
    sql = "SELECT * FROM meetings"
    if "on" in nl_query.lower():
        match = re.search(r"on (\d{4}-\d{2}-\d{2})", nl_query)
        if match:
            date = match.group(1)
            sql = f"SELECT * FROM meetings WHERE date='{date}'"
    results = query_db(sql)
    return {"results": results}
