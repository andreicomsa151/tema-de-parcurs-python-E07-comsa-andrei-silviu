class Employee:
    """Common base class for all employees"""
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.emp_count += 1

    def display_emp_count(self):
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.emp_count -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department
        # Adaugam taskurile primite (dict de forma {nume_task: status})
        for task_name, status in task.items():
            self.modify_task(task_name, status)
        Manager.mgr_count += 1

    # Pentru X % 6 == 0, afisam doar salariul
    def display_employee(self):
        print("Salary:", self.salary)


if __name__ == "__main__":
    # Obiect Employee (din fisierul initial)
    emp1 = Employee("Alin", 5000)

    # Y / 5 = 1 obiect Manager, cu round(Y / 6) = 1 task
    # Departamentul contine prefixul echipei E07 si numele de familie separate cu '_'
    mgr1 = Manager(
        name="Andrei Silviu Comsa",
        salary=8500,
        task={"Implementare tema Python": "In progress"},
        position="Team Lead",
        department="E07_Comsa_Stan"
    )

    print("--- Afisare Manager ---")
    mgr1.display_employee()

    print("--- Afisare Employee ---")
    emp1.display_employee()

    print("--- Valoare emp_count ---")
    print("emp_count din instanta Employee:", emp1.emp_count)
    print("emp_count din instanta Manager:", mgr1.emp_count)
