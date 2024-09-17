
# Python class member types
#   - instance members (attributes and methods) -- attached to the object
#   - class members (attributes and methods) -- attached to the class
#   - static members (methods) -- related to the class

class Ticket:
    # class attributes
    half_ticket = 5
    full_ticket = 10

    def __init__(self, half):
        # instance attribute
        self.__is_half = half

    def __str__(self):
        if self.__is_half:
            return f"Half Ticket: Rs.{Ticket.half_ticket}/-"
        else:
            return f"Full Ticket: Rs.{Ticket.full_ticket}/-"

    @classmethod
    def display_ticket_rates(cls):
        print("Full Ticket Rate: ", cls.full_ticket)
        print("Half Ticket Rate: ", cls.half_ticket)

    @staticmethod
    def total_ticket(tick_list):
        total = 0
        for tk in tick_list:
            cost = Ticket.half_ticket if tk.__is_half else Ticket.full_ticket
            total += cost
        return total


tickets = [
    Ticket(half=False),
    Ticket(half=True),
    Ticket(half=False),
    Ticket(half=True)
]
for tk in tickets:
    print(tk)

Ticket.display_ticket_rates()

result = Ticket.total_ticket(tickets)
print("Total ticket amount :", result)
