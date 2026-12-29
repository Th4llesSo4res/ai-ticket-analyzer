from app.schemas import TicketRequest, TicketAnalysis


def analyze_ticket(ticket: TicketRequest) -> TicketAnalysis:
    text = f"{ticket.title} {ticket.description}".casefold()

    if any(word in text for word in ["fatura", "boleto", "pagamento"]):
        category = "billing"
    elif any(word in text for word in ["internet", "conexão", "lentidão"]):
        category = "technical"
    else:
        category = "other"

    if any(word in text for word in ["urgente", "sem conexão", "sem internet"]):
        priority = "high"
    else:
        priority = "medium"

    return TicketAnalysis(
        category=category,
        priority=priority,
        summary=ticket.description[:200],
        analysis_mode="rules"
    )