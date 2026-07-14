from services.employee_service import EmployeeService


service = EmployeeService()


while True:
    print("\n--- Employee Management System ---")
    print("1. Create Employee")
    print("2. View All Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        id = int(input("Enter employee ID: "))
        name = input("Enter employee name: ")
        email = input("Enter employee email: ")

        service.create_employee(id, name, email)

    elif choice == "2":
        service.get_all_employees()

    elif choice == "3":
        id = int(input("Enter employee ID: "))
        name = input("Enter new name: ")
        email = input("Enter new email: ")

        service.update_employee(id, name, email)

    elif choice == "4":
        id = int(input("Enter employee ID: "))

        service.delete_employee(id)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")