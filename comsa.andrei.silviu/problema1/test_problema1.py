import pytest
from problema1 import Employee, Manager


@pytest.fixture(autouse=True)
def reset_counters():
    """Reseteaza contoarele de clasa inainte de fiecare test."""
    Employee.empCount = 0
    Manager.mgr_count = 0


def test_creare_employee():
    emp = Employee("Alin", "5000")
    assert emp.name == "Alin"
    assert emp.salary == "5000"
    assert emp.tasks == {}
    assert Employee.empCount == 1


def test_creare_manager():
    mgr = Manager(
        name="Andrei-Silviu Comsa",
        salary="8500",
        task={"Implementare tema Python": "In progress"},
        position="Team Lead",
        department="E07_Comsa_Stan"
    )
    assert mgr.name == "Andrei-Silviu Comsa"
    assert mgr.salary == "8500"
    assert mgr.tasks == {"Implementare tema Python": "In progress"}
    assert mgr.position == "Team Lead"
    assert mgr.department == "E07_Comsa_Stan"
    assert Manager.mgr_count == 1
    assert Employee.empCount == 1


def test_update_salary_si_modify_task():
    emp = Employee("Alin", "5000")
    emp.update_salary("6200")
    emp.modify_task("Documentatie", "Completed")
    assert emp.salary == "6200"
    assert emp.tasks["Documentatie"] == "Completed"


def test_display_employee_manager(capsys):
    """Verifica iesirea in consola a metodei Manager.display_employee (X % 6 == 1 -> doar numele)."""
    mgr = Manager(
        name="Andrei-Silviu Comsa",
        salary="8500",
        task={"Implementare tema Python": "In progress"},
        position="Team Lead",
        department="E07_Comsa_Stan"
    )
    mgr.display_employee()
    captured = capsys.readouterr()
    assert "Andrei-Silviu Comsa" in captured.out
    assert "8500" not in captured.out
    assert "E07_Comsa_Stan" not in captured.out


def test_contoare_mostenire():
    emp = Employee("Alin", "5000")
    mgr = Manager(
        name="Andrei-Silviu Comsa",
        salary="8500",
        task={"Implementare tema Python": "In progress"},
        position="Team Lead",
        department="E07_Comsa_Stan"
    )
    assert emp.empCount == 2
    assert mgr.empCount == 2
    assert mgr.mgr_count == 1
