# Core.py
import random  # Used to generate random ticket numbers and seat allocations
import os  # Used to check if the CSV file exists
import csv  # Used to read and write ticket data to a CSV file

# Dictionary representing stadium sections and the seating capacity of the stadium
stadium_sections = {
    "A.North Bank": 500,
    "B.Clock End": 500,
    "C.East Stand": 500,
    "D.West Stand": 500
}

seat_capacity = 2000  # Total number of seats available in the stadium

CSV_FILE = "tickets.csv"  # Define the file where ticket data will be stored so it can be accessed by the code
# Ticket class representing the structure of a ticket and where attributes are initialized.
class Ticket:
    def __init__(self, customer_name, ticket_number, section, seat_number, status="Booked"):
        self.customer_name = customer_name  # Name of the person who booked the ticket
        self.ticket_number = ticket_number  # Unique ticket number
        self.section = section  # Stadium section where the seat is located
        self.seat_number = seat_number  # Seat number within the section
        self.status = status  # Status of the ticket (Booked or Cancelled)

    def ticket_dict(self):  # Here, tickets are converted and details are put into a dictionary format for easy saving
        return {
            "ticket_number": self.ticket_number,
            "customer_name": self.customer_name,
            "section": self.section,
            "seat_number": self.seat_number,
            "status": self.status
        }

# Class to manage ticket operations
class TicketManager:
    def __init__(self):
        self.tickets = self.load_tickets()  # Ticket manager is initialized by loading existing tickets

    def load_tickets(self):  # Load existing tickets and initialize the ticket manager
        if os.path.exists(CSV_FILE):  # Check file existence
            with open(CSV_FILE, "r", newline="") as file:
                return list(csv.DictReader(file))  # Read the existing file and return data from ticket as a list of dictionaries
        return []  # Return an empty list if the file does not exist

    def save_tickets(self):
        with open(CSV_FILE, "w", newline="") as file:
            fieldnames = ["ticket_number", "customer_name", "section", "seat_number", "status"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()  # Write the column headers
            writer.writerows(self.tickets)  # Write the ticket data

    def book_ticket(self, customer_name):
        section = random.choice(list(stadium_sections.keys()))  # Randomly select a section
        seat_number = random.randint(1, stadium_sections[section])  # Random assignment of a seat within the section
        customer_id = random.randint(1, 99)  # Generate a random customer ID
        ticket_extension = f"{random.randint(10000000, 99999999)}"  # Generate an 8-digit random number
        ticket_number = f"{customer_id}-{ticket_extension}"  # Combine customer_id and ticket_extension

        new_ticket = {
            "ticket_number": ticket_number,
            "customer_name": customer_name,
            "section": section,
            "seat_number": seat_number,
            "status": "Booked"
        }
        self.tickets.append(new_ticket)  # Add the new ticket to the list
        self.save_tickets()  # Save updated ticket list to CSV file

        return f"Ticket booked! ✔ Ticket Number: {ticket_number}, Section: {section}, Seat: {seat_number}"

    def cancel_ticket(self, ticket_number):  # Cancel a ticket by changing its status to 'Cancelled'
        for ticket in self.tickets:
            if ticket["ticket_number"] == ticket_number:  # Check if the ticket number exists
                ticket["status"] = "Cancelled"  # Update the status to Cancelled to be recognised by the system
                self.save_tickets()  # Save changes to the CSV file created
                return "Ticket cancelled successfully."
        return "Invalid Ticket Number."  # Update a ticket by changing its section and seat number

    def update_ticket(self, ticket_number):  # Update a ticket by changing its section and seat number
        for ticket in self.tickets:
            if ticket["ticket_number"] == ticket_number:  # Check if ticket exists
                new_section = random.choice(list(stadium_sections.keys()))  # Pick a new section
                new_seat = random.randint(1, stadium_sections[new_section])  # Assign a new seat number
                ticket["section"] = new_section  # Update section
                ticket["seat_number"] = new_seat  # Update seat number
                self.save_tickets()  # Save the changes
                return f"Ticket updated! ✔ Ticket Number: {ticket_number}, New Section: {new_section}, New Seat: {new_seat}"
        return "✘ Invalid Ticket Number."  # Show an error if ticket number is invalid

    def display_tickets(self):  # Places all tickets booked onto one screen
        if not self.tickets:  # Check if there are no tickets
            return "No tickets found!"
        booked_tickets = [ticket for ticket in self.tickets if ticket["status"] == "Booked"]  # Only show booked tickets
        if not booked_tickets:
            return "No booked tickets found!"
        return "\n".join([f"Ticket Number: {ticket['ticket_number']}, Name: {ticket['customer_name']}, Section: {ticket['section']}, Seat: {ticket['seat_number']}" for ticket in booked_tickets])