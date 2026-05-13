# Community Data Processing System
residents = []
issues = []

# Function to register a resident
def register_resident():
    print("--- Register Resident ---")
    name = input("Enter name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    address = input("Enter address: ")
    contact = input("Enter contact: ")

    resident = {
        "name": name,
        "age": age,
        "gender": gender,
        "address": address,
        "contact": contact
    }

    residents.append(resident)
    print(" Resident registered successfully!")


# Function to view residents
def view_residents():
    print("--- Resident List ---")
    if not residents:
        print("No residents found.")
        return

    for i, r in enumerate(residents, start=1):
        print(f"{i}. {r['name']} | {r['age']} | {r['gender']} | {r['address']} | {r['contact']}")
    print()


# Function to record an issue
def record_issue():
    print("--- Record Issue ---")
    resident_name = input("Enter resident name: ")
    issue_description = input("Enter issue description: ")

    issue = {
        "resident": resident_name,
        "description": issue_description
    }

    issues.append(issue)
    print(" Issue recorded successfully!")


# Function to view issues
def view_issues():
    print("--- Issues List ---")
    if not issues:
        print("No issues recorded.")
        return

    for i, issue in enumerate(issues, start=1):
        print(f"{i}. {issue['resident']} - {issue['description']}")
    print()


# Main menu function
def menu():
    while True:
        print("=== Community Data Processing System ===")
        print("1. Register Resident")
        print("2. View Residents")
        print("3. Record Issue")
        print("4. View Issues")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            register_resident()
        elif choice == "2":
            view_residents()
        elif choice == "3":
            record_issue()
        elif choice == "4":
            view_issues()
        elif choice == "5":
            print("Exiting system...")
            break
        else:
            print(" Invalid choice. Try again.")


# Run the system
menu()