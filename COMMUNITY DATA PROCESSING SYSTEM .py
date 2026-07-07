# ==========================================
# COMMUNITY DATA PROCESSING SYSTEM (CDPS)
# ==========================================

# List to store resident records
residents = []

# Constant
MAX_RESIDENTS = 100


# Function to register a resident
def register_resident():
    if len(residents) >= MAX_RESIDENTS:
        print("\nMaximum number of residents reached!")
        return

    print("\n===== REGISTER NEW RESIDENT =====")

    resident_id = input("Resident ID: ")
    name = input("Full Name: ")
    age = int(input("Age: "))
    gender = input("Gender (Male/Female): ")
    occupation = input("Occupation: ")
    status = input("Employment Status (Employed/Unemployed): ")
    phone = input("Phone Number: ")

    resident = {
        "ID": resident_id,
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Occupation": occupation,
        "Status": status,
        "Phone": phone
    }

    residents.append(resident)

    print("\nResident registered successfully!")


# Function to display all residents
def view_residents():
    if len(residents) == 0:
        print("\nNo resident records found.")
        return

    print("\n==================== RESIDENT LIST ====================")
    print("{:<8} {:<20} {:<6} {:<10} {:<15} {:<15}".format(
        "ID", "Name", "Age", "Gender", "Occupation", "Status"))
    print("-" * 80)

    for resident in residents:
        print("{:<8} {:<20} {:<6} {:<10} {:<15} {:<15}".format(
            resident["ID"],
            resident["Name"],
            resident["Age"],
            resident["Gender"],
            resident["Occupation"],
            resident["Status"]
        ))


# Function to search resident
def search_resident():
    if len(residents) == 0:
        print("\nNo records available.")
        return

    search_id = input("\nEnter Resident ID: ")

    found = False

    for resident in residents:
        if resident["ID"] == search_id:
            print("\n===== RESIDENT FOUND =====")
            print("Resident ID :", resident["ID"])
            print("Name        :", resident["Name"])
            print("Age         :", resident["Age"])
            print("Gender      :", resident["Gender"])
            print("Occupation  :", resident["Occupation"])
            print("Status      :", resident["Status"])
            print("Phone       :", resident["Phone"])
            found = True
            break

    if not found:
        print("\nResident not found.")


# Function to display community statistics
def community_statistics():
    if len(residents) == 0:
        print("\nNo resident data available.")
        return

    total = len(residents)
    male = 0
    female = 0
    employed = 0
    unemployed = 0
    total_age = 0

    for resident in residents:
        total_age += resident["Age"]

        if resident["Gender"].lower() == "male":
            male += 1
        elif resident["Gender"].lower() == "female":
            female += 1

        if resident["Status"].lower() == "employed":
            employed += 1
        elif resident["Status"].lower() == "unemployed":
            unemployed += 1

    average_age = total_age / total

    print("\n========== COMMUNITY STATISTICS ==========")
    print("Total Residents :", total)
    print("Male            :", male)
    print("Female          :", female)
    print("Employed        :", employed)
    print("Unemployed      :", unemployed)
    print("Average Age     : {:.2f} Years".format(average_age))


# Main menu
def main():
    while True:
        print("\n========================================")
        print(" COMMUNITY DATA PROCESSING SYSTEM")
        print("========================================")
        print("1. Register Resident")
        print("2. View All Residents")
        print("3. Search Resident")
        print("4. Community Statistics")
        print("5. Exit")
        print("========================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_resident()

        elif choice == "2":
            view_residents()

        elif choice == "3":
            search_resident()

        elif choice == "4":
            community_statistics()

        elif choice == "5":
            print("\nThank you for using the Community Data Processing System.")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Start the program
main()