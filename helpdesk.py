import datetime

tickets = []

users = {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
}


def load_tickets():
    try:
        with open("tickets.txt", "r") as file:
            for line in file:
                parts = line.strip().split("|")

                # Backward compatibility
                if len(parts) == 5:
                    ticket_id, name, issue, status, date = parts
                    priority = "Medium"
                else:
                    ticket_id, name, issue, status, priority, date = parts

                tickets.append({
                    "id": ticket_id,
                    "name": name,
                    "issue": issue,
                    "status": status,
                    "priority": priority,
                    "date": date
                })
    except FileNotFoundError:
        pass


def save_ticket(ticket):
    with open("tickets.txt", "a") as file:
        file.write(
            f"{ticket['id']}|{ticket['name']}|{ticket['issue']}|{ticket['status']}|{ticket['priority']}|{ticket['date']}\n"
        )


def login():
    print("\n--- LOGIN ---")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]["password"] == password:
        print("✅ Login successful\n")
        return username, users[username]["role"]

    print("❌ Invalid login\n")
    return None, None


def choose_priority():
    print("Select priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    choice = input("Choose: ")

    if choice == "1":
        return "High"
    elif choice == "2":
        return "Medium"
    elif choice == "3":
        return "Low"
    else:
        print("Invalid choice, defaulting to Medium")
        return "Medium"


def create_ticket(username):
    issue = input("Describe your issue: ")
    priority = choose_priority()

    ticket_id = f"TKT{len(tickets)+1:03}"
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    ticket = {
        "id": ticket_id,
        "name": username,
        "issue": issue,
        "status": "Open",
        "priority": priority,
        "date": date
    }

    tickets.append(ticket)
    save_ticket(ticket)
    print(f"✅ Ticket {ticket_id} created with {priority} priority\n")


def view_tickets(role, username):
    print("\n--- Tickets ---")
    found = False

    for t in tickets:
        if role == "admin" or t["name"] == username:
            print(
                f"{t['id']} | {t['name']} | {t['issue']} | "
                f"{t['status']} | {t['priority']} | {t['date']}"
            )
            found = True

    if not found:
        print("No tickets found.")
    print()


def update_ticket():
    ticket_id = input("Enter Ticket ID: ")

    for t in tickets:
        if t["id"] == ticket_id:
            print(f"Current status: {t['status']}")
            new_status = input("New status (Open / In Progress / Closed): ")
            t["status"] = new_status
            print("✅ Ticket updated\n")
            return

    print("❌ Ticket not found\n")


def user_menu(username):
    while True:
        print("USER MENU")
        print("1. Create Ticket")
        print("2. View My Tickets")
        print("3. Logout")

        choice = input("Choose: ")

        if choice == "1":
            create_ticket(username)
        elif choice == "2":
            view_tickets("user", username)
        elif choice == "3":
            break
        else:
            print("Invalid option\n")


def admin_menu():
    while True:
        print("ADMIN MENU")
        print("1. View All Tickets")
        print("2. Update Ticket Status")
        print("3. Logout")

        choice = input("Choose: ")

        if choice == "1":
            view_tickets("admin", "")
        elif choice == "2":
            update_ticket()
        elif choice == "3":
            break
        else:
            print("Invalid option\n")


def main():
    load_tickets()

    while True:
        username, role = login()
        if role == "admin":
            admin_menu()
        elif role == "user":
            user_menu(username)


main()
