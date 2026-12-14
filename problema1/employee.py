import math


class Employee:
    """Common base class for all employees"""
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {} # dict with task_name:status
        Employee.emp_count += 1

    def display_emp_count(self):
        "Displays the number of employees"
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__ (self):
        Employee.emp_count -=1


    def update_salary(self, new_salary):
        self.salary = new_salary

## Typical status(es) for tasks in companies
##    New - just created
##    Pending / Asigned - manager asigned it to an employee
##    In progress - employee still working on it
##    Completed /Done - finished succesfully
##    Rejected - just created
##    Deprecated - no longer relevant
##    Blocked - hit a roadblock, can no longer work on it

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name]=status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


class Manager(Employee):
    """Clasa Manager mosteneste clasa Employee"""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)  # apeleaza constructorul din Employee
        self.tasks = dict(task)         # task = dictionar {nume_task: status}
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # X = 6 (Cosmin) -> X % 6 == 0 -> afisam doar salariul
        print("Salary: ", self.salary)

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


# X = len("Cosmin") = 6, Y = len("Grosu") = 5
X = len("Cosmin")
Y = len("Grosu")
NR_MANAGERI = Y // 5             # 5 // 5 = 1 manager
NR_TASKURI = math.ceil(Y / 6)    # 5 / 6 = 0.83 -> rotunjit in sus = 1 task
DEPARTAMENT = "E11_Lazar_Grosu"        # numarul echipei + numele de familie din echipa


def creeaza_manageri():
    pozitii = ["Team Lead", "Scrum Master", "Dev", "QA", "Support"]
    manageri = []
    for i in range(NR_MANAGERI):
        taskuri = {}
        for j in range(NR_TASKURI):
            taskuri[f"Task{j + 1}"] = "New"
        mgr = Manager(f"Manager{i + 1}", 7000 + i * 500, taskuri,
                      pozitii[i % len(pozitii)], DEPARTAMENT)
        manageri.append(mgr)
    return manageri


if __name__ == "__main__":
    print(f"X = {X}, X % 6 = {X % 6}")
    print(f"Y = {Y}, manageri = {NR_MANAGERI}, taskuri / manager = {NR_TASKURI}")

    emp1 = Employee("Alin", "5000")
    emp2 = Employee("Ana", "4500")
    manageri = creeaza_manageri()

    print("\n--- Employee ---")
    for e in [emp1, emp2]:
        e.display_employee()

    print("\n--- Manager ---")
    for m in manageri:
        m.display_employee()

    print("\n--- emp_count ---")
    print("emp_count pentru o instanta Employee:", emp1.emp_count)
    print("emp_count pentru o instanta Manager:", manageri[0].emp_count)
    print("mgr_count:", Manager.mgr_count)
