# CLI.py
from Core import TicketManager  # Import the TicketManager from the core logic
import time  # Import the time module to add delays for better user experience

# Main function to interact with the ticket system
def main():
    manager = TicketManager()  # Initialize ticket manager which creates an instance

    while True:
        # Display menu options
        print("\n<<<Ticket Reservation System>>>")
        print("1. Book Ticket")
        print("2. Cancel Ticket")
        print("3. Update Ticket")
        print("4. View Tickets")
        print("5. EXIT")

        choice = input("Select an option (1-5): ")  # Ask the user for input

        if choice == "1":  # Book a new ticket
            customer_name = input("Enter your name: ")
            print(manager.book_ticket(customer_name))
        elif choice == "2":  # Cancel an existing ticket
            ticket_number = input("Enter ticket number to cancel: ")
            print(manager.cancel_ticket(ticket_number))
        elif choice == "3":  # Update an existing ticket
            ticket_number = input("Enter ticket number to update: ")
            print(manager.update_ticket(ticket_number))
        elif choice == "4":  # View all booked tickets
            print(manager.display_tickets())
        elif choice == "5":  # Exit the program
            print("Exiting...")
            time.sleep(2)  # Add a delay before exiting
            break
        else:
            print("Invalid choice. Please try again.")  # Handle invalid inputs

if __name__ == "__main__":
    main()