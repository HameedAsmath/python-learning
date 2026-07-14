class Employee:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email
    
    def display(self):
        print(f"ID: {self.id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}")