class Employee:
    """Common base class for all employees"""
    empCount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}  # dict with task_name:status
        Employee.empCount += 1

    def display_emp_count(self):
        """Displays the number of employees"""
        print(f"Total number of employee(s) is {Employee.empCount}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.empCount -= 1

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
    """Clasa derivata din Employee pentru managerii de echipa."""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department
        if isinstance(task, dict):
            for task_name, status in task.items():
                self.modify_task(task_name, status)
        elif isinstance(task, str):
            self.modify_task(task)
        Manager.mgr_count += 1

    def display_employee(self):
        # Regula X % 6 == 1 (13 % 6 == 1): afiseaza doar numele angajatului
        print("Name : ", self.name)


if __name__ == "__main__":
    # Parametri personali (Comsa Andrei-Silviu, Echipa E07):
    # X = 13 (Andrei-Silviu = 6 + 1 + 6), Y = 5 (Comsa = 5), X % 6 = 1
    # Y / 5 = 1 obiect Manager, cu round(Y / 6) = 1 task
    emp1 = Employee("Alin", "5000")
    mgr1 = Manager(
        name="Andrei-Silviu Comsa",
        salary="8500",
        task={"Implementare tema Python": "In progress"},
        position="Team Lead",
        department="E07_Comsa_Stan"
    )

    print("--- Afisare Manager (X % 6 == 1 -> doar numele) ---")
    mgr1.display_employee()
    print("--- Afisare Employee ---")
    emp1.display_employee()

    print("--- Contoare de clasa ---")
    print("empCount din instanta Employee:", emp1.empCount)
    print("empCount din instanta Manager:", mgr1.empCount)
    print("mgr_count din instanta Manager:", mgr1.mgr_count)
