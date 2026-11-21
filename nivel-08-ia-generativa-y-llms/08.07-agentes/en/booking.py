from agent import run_agent
from tools import TOOLS

def book_ticket(title: str, time: str) -> str:
    """Books a ticket for a movie at a given time, such as 10:00 PM."""
    answer = input(f"Book \"{title}\" at {time}? (y/n) ")
    if answer.strip().lower() != "y":
        return "The user said no. Nothing was booked."
    print(f"(simulation) Ticket booked: {title}, {time}")
    return "Ticket booked."

tools = TOOLS | {"book_ticket": book_ticket}
run_agent("Book me a ticket for Teo's Dream at 10:00 PM.", tools)
