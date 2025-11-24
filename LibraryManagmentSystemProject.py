




class Ticket:
    def __init__(self, passenger_name, source, destination, travel_date, status):
        self.passenger_name = passenger_name
        self.source = source
        self.destination = destination
        self.travel_date = travel_date
        self.status = status

    def __str__(self):
        return f"{self.id}. {self.passenger_name} | {self.source} → {self.destination} | {self.status} | Date: {self.travel_date}"


class RailwaySystem:
    def __init__(self):
        self.tickets = {}
        self.next_id = 1

    def book_ticket(self, passenger_name, source, destination, travel_date, status="Booked"):
        ticket = Ticket(passenger_name, source, destination, travel_date, status)
        ticket.id = self.next_id
        self.tickets[self.next_id] = ticket
        self.next_id += 1

        return f"✔ Ticket {ticket.id} booked successfully!"

    def view_all_tickets(self):
        if not self.tickets:
            print("⚠ No tickets found.")
            return
        
        print("\n----- All Tickets -----")
        for ticket in self.tickets.values():
            print(ticket)

    def view_ticket(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        if ticket:
            print("\n----- Ticket Details -----")
            print(ticket)
        else:
            print(f"⚠ Ticket {ticket_id} not found.")

    def update_ticket(self, ticket_id, passenger_name=None, source=None, destination=None, travel_date=None, status=None):
        ticket = self.tickets.get(ticket_id)
        if ticket:
            if passenger_name: ticket.passenger_name = passenger_name
            if source: ticket.source = source
            if destination: ticket.destination = destination
            if travel_date: ticket.travel_date = travel_date
            if status: ticket.status = status

            print(f"✔ Ticket {ticket_id} updated successfully!")
        else:
            print(f"⚠ Ticket {ticket_id} not found.")

    def cancel_ticket(self, ticket_id):
        if ticket_id in self.tickets:
            del self.tickets[ticket_id]
            print(f"✔ Ticket {ticket_id} canceled successfully!")
        else:
            print(f"⚠ Ticket {ticket_id} not found.")


# -------- Testing --------

system = RailwaySystem()

print(system.book_ticket("Urvashi", "Pune", "Mumbai", "25-12-2025"))
print(system.book_ticket("Rita", "Nagpur", "Delhi", "30-12-2025"))

system.view_all_tickets()

system.update_ticket(2, status="Confirmed")

system.view_ticket(2)

system.view_all_tickets()

system.cancel_ticket(1)

system.view_all_tickets()
