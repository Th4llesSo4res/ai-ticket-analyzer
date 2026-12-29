from fastapi import FastAPI

from app.schemas import TicketRequest, TicketAnalysis
from app.analyzer import analyze_ticket


app = FastAPI(
    title="AI Ticket Analyzer",
    description="API for intelligent support ticket analysis.",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "online"}


@app.post(
    "/tickets/analyze",
    response_model=TicketAnalysis,
    tags=["Tickets"]
)
def analyze(ticket: TicketRequest):
    return analyze_ticket(ticket)