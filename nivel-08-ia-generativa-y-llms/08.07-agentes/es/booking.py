from agent import run_agent
from tools import TOOLS

def book_ticket(title: str, time: str) -> str:
    """Reserva una entrada para una película a una hora, como 22:00."""
    answer = input(f"¿Reservo «{title}» a las {time}? (s/n) ")
    if answer.strip().lower() != "s":
        return "La persona ha dicho que no. No se ha reservado nada."
    print(f"(simulación) Entrada reservada: {title}, {time}")
    return "Entrada reservada."

tools = TOOLS | {"book_ticket": book_ticket}
run_agent("Resérvame una entrada para El sueño de Teo a las 22:00.", tools)
