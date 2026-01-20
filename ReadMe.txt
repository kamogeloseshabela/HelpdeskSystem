# Python Helpdesk Ticketing System #

A command-line based helpdesk ticketing system built with Python to simulate a real-world IT support workflow.  
This project demonstrates core Python fundamentals, role-based access control, and persistent data storage.

---

## Project Overview ##

The Python Helpdesk Ticketing System allows users to log IT-related issues as tickets and enables administrators to manage and resolve them.

The system is designed to reflect how IT helpdesks operate in organizations, with emphasis on logic, structure, and reliability rather than graphical interfaces.

---

## User Roles ##

### Admin ###
- View all tickets
- Update ticket statuses (Open, In Progress, Closed)
- Manage overall ticket flow

### User ###
- Create new support tickets
- View only their own submitted tickets

This separation ensures role-based access control, a key concept in real IT systems.

---

## Features ##

- Menu-driven command-line interface
- Ticket creation and status tracking
- Role-based authentication (Admin and User)
- Persistent storage using text files
- Input validation to prevent invalid entries
- Modular and well-structured Python code

---

## Python Concepts Demonstrated ##

- Functions
- Dictionaries
- Lists
- File handling
- Loops and conditionals
- Input validation

---

## Why Command-Line Interface (CLI)? ##

The command-line interface was chosen to:
- Focus on core programming logic
- Avoid unnecessary graphical complexity
- Demonstrate backend-style system design
- Build a strong foundation in Python programming

CLI applications are commonly used in IT support, system administration, and backend development environments.

---

## How to Run the Project ##

### Requirements ###
- Python 3.x installed

### Steps ###
```bash
git clone https://github.com/kamogeloseshabela/HelpdeskSystem.git
cd HelpdeskSystem
python helpdesk.py
