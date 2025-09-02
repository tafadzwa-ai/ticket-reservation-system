# 🎟 Ticket Reservation System

A Python-based ticket reservation system that allows users to **book, update, cancel, and view tickets** for a stadium event.  
It supports both a **Command Line Interface (CLI)** and a **Graphical User Interface (GUI)** built with `tkinter`.  
All tickets are saved to a CSV file for persistence across sessions.

---

## ✨ Features
- **Ticket Booking** → automatically assigns a stadium section and seat.
- **Ticket Management** → cancel or update existing tickets (with reassignment).
- **Persistent Storage** → tickets saved in `tickets.csv`.
- **Dual Interfaces**:
  - `CLI.py` → simple text-based interface.
  - `GUI.py` → Tkinter-powered graphical interface.
- **Core Logic** encapsulated in `Core.py` for clean separation.

---

## 🛠 Tech Stack
- **Language**: Python 3  
- **Libraries**: `tkinter`, `csv`, `random`, `os`  
- **Storage**: CSV (`tickets.csv`)

---

## 🚀 How to Run

### Run CLI version:
```bash
python CLI.py
