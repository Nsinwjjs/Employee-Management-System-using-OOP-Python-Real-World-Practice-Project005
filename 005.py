# ===============================
# Employee Management System
# OOP Wrapper Project (PR-5)
# ===============================

class Employee:
    def __init__(self, employee_id=None, name="", age=0, salary=0.0):
        self.__employee_id = employee_id    # private
        self.name = name
        self.age = age
        self.__salary = salary              # private

    # Getter and Setter for employee_id
    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    # Getter and Setter for salary
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Salary must be positive!")

    def display(self):
        print("\n--- Employee Details ---")
        print("ID:", self.__employee_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.__salary)

    def __del__(self):
        print(f"Employee object with ID {self.__employee_id} destroyed")


# ===============================
# Manager Class (Derived Class)
# ===============================
class Manager(Employee):
    def __init__(self, employee_id, name, age, salary, department):
        super().__init__(employee_id, name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)
        print("Role: Manager")


# ===============================
# Developer Class (Derived Class)
# ===============================
class Developer(Employee):
    def __init__(self, employee_id, name, age, salary, programming_language):
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming Language:", self.programming_language)
        print("Role: Developer")


# ===============================
# Menu Driven Interface
# ===============================
def main_menu():
    employees = []

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Manager")
        print("2. Add Developer")
        print("3. Display All Employees")
        print("4. Check Inheritance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            emp_id = int(input("Enter ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            salary = float(input("Enter Salary: "))
            dept = input("Enter Department: ")

            m = Manager(emp_id, name, age, salary, dept)
            employees.append(m)
            print("Manager added successfully!")

        elif choice == "2":
            emp_id = int(input("Enter ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            salary = float(input("Enter Salary: "))
            lang = input("Enter Programming Language: ")

            d = Developer(emp_id, name, age, salary, lang)
            employees.append(d)
            print("Developer added successfully!")

        elif choice == "3":
            if not employees:
                print("No employees found!")
            else:
                for emp in employees:
                    emp.display()

        elif choice == "4":
            print("\nInheritance Check:")
            print("Is Manager subclass of Employee?",
                  issubclass(Manager, Employee))
            print("Is Developer subclass of Employee?",
                  issubclass(Developer, Employee))

        elif choice == "5":
            print("Exiting program... Thank you!")
            break

        else:
            print("Invalid choice! Try again.")


