# GUI.py
import tkinter as tk
from tkinter import messagebox, Toplevel, simpledialog, ttk  # Import necessary modules
from Core import TicketManager  # Import the TicketManager from core logic

# Class to handle GUI operations
class TicketGUI:
    def __init__(self, root):
        self.manager = TicketManager()  # Create an instance of TicketManager
        self.root = root
        self.root.title("Warriors Ticket Portal")  # Set the window title
        self.root.configure(bg="red")  # Set background color to red

        # Create GUI elements
        tk.Label(
            root, text="<<<Warriors Ticket Portal>>>",
            font=("Georgia", 16, "bold italic"), fg="red"
        ).pack(pady=10)

        buttons = [
            ("Book a Ticket", self.book_ticket),
            ("Cancel a Ticket", self.cancel_ticket),
            ("Update a Ticket", self.update_ticket),
            ("View Ticket Report", self.display_tickets),
            ("Exit", root.quit)
        ]

        for text, command in buttons:
            tk.Button(root, text=text, command=command, fg="black" if text != "Exit" else "red").pack(
                fill=tk.X, padx=30, pady=5
            )

    # Functions to handle button actions
    def book_ticket(self):
        name = simpledialog.askstring("Book Ticket", "Enter customer name:")
        if name:
            result = self.manager.book_ticket(name)
            messagebox.showinfo("Ticket Booked", result)

    def cancel_ticket(self):
        ticket_number = simpledialog.askstring("Cancel Ticket", "Enter ticket number:")
        if ticket_number:
            result = self.manager.cancel_ticket(ticket_number)
            messagebox.showinfo("Cancel Ticket", result)

    def update_ticket(self):
        ticket_number = simpledialog.askstring("Update Ticket", "Enter ticket number:")
        if ticket_number:
            result = self.manager.update_ticket(ticket_number)
            messagebox.showinfo("Update Ticket", result)

    def display_tickets(self):
        tickets = self.manager.tickets
        if not tickets:
            messagebox.showinfo("Ticket Report", "No tickets found!")
            return

        window = Toplevel(self.root)  # Create a new window for displaying tickets
        window.title("Ticket Report")
        window.geometry("600x400")
        window.resizable(False, False)

        # Treeview widget to display the tickets in a tabular format
        tree = ttk.Treeview(
            window, columns=("Ticket Number", "Customer Name", "Section", "Seat Number", "Status"), show="headings"
        )
        tree.heading("Ticket Number", text="Ticket Number")
        tree.heading("Customer Name", text="Customer Name")
        tree.heading("Section", text="Section")
        tree.heading("Seat Number", text="Seat Number")
        tree.heading("Status", text="Status")

        # Set column widths
        tree.column("Ticket Number", width=100)
        tree.column("Customer Name", width=150)
        tree.column("Section", width=80)
        tree.column("Seat Number", width=80)
        tree.column("Status", width=90)

        # Insert tickets into the Treeview
        for ticket in tickets:
            tree.insert("", "end", values=(
                ticket["ticket_number"], ticket["customer_name"], ticket["section"], ticket["seat_number"], ticket["status"]
            ))

        tree.pack(fill=tk.BOTH, expand=True)

# Main application loop
if __name__ == "__main__":
    root = tk.Tk()  # Create the main application window
    TicketGUI(root)  # Initialize the GUI
    root.mainloop()  # Run the application