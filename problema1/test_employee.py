from employee import Employee, Manager, X, Y, NR_MANAGERI, NR_TASKURI, creeaza_manageri


def test_x_si_y():
    assert X == 6
    assert Y == 5
    assert X % 6 == 0


def test_manager_mosteneste_employee():
    m = Manager("Test", 6000, {"T1": "New"}, "Dev", "E11_Lazar_Grosu")
    assert isinstance(m, Employee)
    assert m.position == "Dev"
    assert m.department == "E11_Lazar_Grosu"


def test_mgr_count_creste():
    inainte = Manager.mgr_count
    m = Manager("Test", 6000, {}, "QA", "E11_Lazar_Grosu")
    assert Manager.mgr_count == inainte + 1


def test_manager_creste_si_emp_count():
    inainte = Employee.emp_count
    m = Manager("Test", 6000, {}, "QA", "E11_Lazar_Grosu")
    assert Employee.emp_count == inainte + 1


def test_display_employee_afiseaza_doar_salariul(capsys):
    m = Manager("Ion", 8000, {"T1": "New"}, "Team Lead", "E11_Lazar_Grosu")
    m.display_employee()
    afisat = capsys.readouterr().out
    assert "8000" in afisat
    assert "Ion" not in afisat


def test_numar_manageri_si_taskuri():
    manageri = creeaza_manageri()
    assert len(manageri) == NR_MANAGERI == 1
    for m in manageri:
        assert len(m.tasks) == NR_TASKURI == 1
