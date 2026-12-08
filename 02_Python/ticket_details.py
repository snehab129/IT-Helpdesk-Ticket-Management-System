
import random

print("===== IT HELPDESK TICKET SYSTEM =====")

# Employee information
employee_name = input("Rahul").strip()
department = input("HR").strip()
issue = input("Outlook not working: ").strip()

# Validate employee details
if not employee_name or not department or not issue:
    print("\nERROR: All fields are compulsory.")
    
else:
    # Select priority
    print("2-medium")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Enter priority (1/2/3): ").strip()

    if priority_choice == "1":
        priority = "High"
    elif priority_choice == "2":
        priority = "Medium"
    elif priority_choice == "3":
        priority = "Low"
    else:
        priority = None

    if priority is None:
        print("ERROR: Invalid priority!")

    else:
        # Generate ticket
        ticket_id = "T" + str(random.randint(100, 999))

        print("\n===== TICKET REGISTERED =====")
        print("Ticket ID:", ticket_id)
        print("Employee:", employee_name)
        print("Department:", department)
        print("Issue:", issue)
        print("Priority:", priority)
        print("Status: Open")

        print("\nTicket registered successfully!")

