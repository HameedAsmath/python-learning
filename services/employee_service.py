from models.employee import Employee

class EmployeeService:
    def __init__(self):
        self.employees = []
    
    def create_employee(self, id, name, email):
        employee = Employee(id, name, email)
        self.employees.append(employee)
        print(f"Employee created: {employee.display()}")

    def get_all_employees(self):
        if not self.employees:
            print("No employees found")
            return
        for employee in self.employees:
            print(employee.display())

    def get_employee_by_id(self, id):
        for employee in self.employees:
            if employee.id == id:
                return employee
        return None
    
    def update_employee(self, id, name, email):
        for employee in self.employees:
            if employee.id == id:
                employee.name = name
                employee.email = email
                print(f"Employee updated: {employee.display()}")
                return
    
    def delete_employee(self, id):
        for employee in self.employees:
            if employee.id == id:
                self.employees.remove(employee)
                print(f"Employee deleted: {employee.display()}")
                return
        print(f"Employee with ID {id} not found")
        return
    
    