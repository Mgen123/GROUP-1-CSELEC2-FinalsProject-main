class TicketService:
    def format_ticket(self, number: int) -> str:
        return f"T-{number:03d}"
