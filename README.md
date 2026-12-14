# Tema de parcurs – Grosu Cosmin

## Calculul lui X și Y

- Prenume: **Cosmin** → X = 6 litere → **X % 6 = 0**
- Nume de familie: **Grosu** → Y = 5 litere

Ce înseamnă asta pentru rezolvarea mea:
- **Problema 1:** `X % 6 == 0` → metoda `display_employee` din `Manager` afișează **doar salariul** angajatului.
- **Problema 1:** `Y / 5 = 5 / 5 = 1` (folosind `Y // 5 = 1` întreg) → **1 obiect** `Manager`.
- **Problema 1:** `Y / 6 = 5 / 6 ≈ 0.8333` → rotunjit în sus cu `math.ceil(Y / 6)` → **1 task** per manager (evită obținerea a `0` task-uri la împărțirea întreagă `5 // 6`).
- **Problema 2:** primele **6** valori (`Durata`, `Puls`, `Calorii`), ultimele **5** valori (`Durata`, `Puls`), culori **negru** (`Durata`), **roșu** (`Puls`), marker **cerc** (`"o"`), conform liniei `X % 6 == 0` din tabel.

## Structura folderului

```
grosu.cosmin/
├── README.md
├── problema1/
│   ├── employee.py        # clasa Employee + clasa Manager + programul principal
│   └── test_employee.py   # teste automate cu pytest
└── problema2/
    ├── data.csv           # fișierul de intrare inclus direct aici
    ├── plot_data.py       # citirea cu pandas + graficele cu matplotlib
    └── gui.py             # interfață nativă tkinter cu butoane pentru grafice
```

## Prerequisites & run (inclusiv pe alt calculator)

1. **Python 3** instalat și adăugat în `PATH` (verificabil prin `python --version` sau `python3 --version`). Pe Windows, `tkinter` este inclus în distribuția standard Python; pe unele distribuții Linux poate fi nevoie de `python3-tk`.
2. **Pachete externe** necesare:
   ```bash
   pip install pandas matplotlib pytest
   ```
3. **Fișierul `data.csv`:** este deja inclus în `problema2/data.csv`, iar `plot_data.py` construiește calea relativ la locația fișierului (`os.path.dirname(os.path.abspath(__file__))`), deci funcționează indiferent din ce folder rulezi comanda.

Comenzi de rulare (din folderul respectiv):

| Ce rulezi | Comanda |
|---|---|
| Problema 1 (program principal) | `python employee.py` |
| Testele automate Problema 1 | `python -m pytest` |
| Problema 2 (ferestre matplotlib) | `python plot_data.py` |
| Problema 2 (interfață grafică tkinter) | `python gui.py` |

## Explicație – Problema 1 (`problema1/employee.py`)

- **Liniile 6, 12, 16, 22:** am redenumit atributul de clasă din `empCount` în `emp_count` (și referințele aferente), deoarece metoda `display_emp_count` din scheletul inițial folosea `Employee.emp_count` și cerința cere afișarea atributului `emp_count`.
- **Linia 47:** `class Manager(Employee)` definește clasa `Manager` care moștenește `Employee`.
- **Linia 49:** `mgr_count = 0` este variabilă de clasă (`int`), comună tuturor instanțelor `Manager`.
- **Linia 51:** constructorul `def __init__(self, name, salary, task, position, department):` primește exact argumentele cerute.
- **Linia 52:** `super().__init__(name, salary)` inițializează `name`, `salary`, `tasks` și incrementează `Employee.emp_count`.
- **Linia 53:** `self.tasks = dict(task)` copiază dicționarul `{nume_task: status}` primit ca argument.
- **Liniile 54–55:** `self.position = position` și `self.department = department` (reținute ca `str`).
- **Linia 56:** `Manager.mgr_count += 1` contorizează obiectele `Manager` create.
- **Liniile 58–60:** suprascrierea metodei `display_employee` pentru `X % 6 == 0`, afișând doar salariul (`print("Salary: ", self.salary)`).
- **Liniile 62–64:** destructorul `__del__` decrementează `Manager.mgr_count` și apelează `super().__del__()` pentru a decrementa și `Employee.emp_count`.
- **Liniile 68–72:** calculul lui `X = 6`, `Y = 5`, `NR_MANAGERI = Y // 5` (`int`), `NR_TASKURI = math.ceil(Y / 6)` (`int`) și `DEPARTAMENT` (`str`, formatat `numar_echipa_nume`).
- **Liniile 75–85:** `creeaza_manageri()` construiește lista de obiecte `Manager`, fiecare având `NR_TASKURI` intrări în dicționarul `tasks`.
- **Liniile 88–107:** blocul `if __name__ == "__main__":` creează instanțele `Employee` și `Manager`, apelează `display_employee()` pentru toate și afișează `emp_count` pe o instanță `Employee` (`emp1.emp_count`), pe o instanță `Manager` (`manageri[0].emp_count`) și `Manager.mgr_count`.

### Teste (`problema1/test_employee.py`) – bonificație `pytest`

- Conține 6 funcții de test (`test_x_si_y`, `test_manager_mosteneste_employee`, `test_mgr_count_creste`, `test_manager_creste_si_emp_count`, `test_display_employee_afiseaza_doar_salariul`, `test_numar_manageri_si_taskuri`) care verifică moștenirea, contoarele, afișarea salariului prin `capsys` și numărul de manageri/task-uri.

## Explicație – Problema 2

### `problema2/plot_data.py`

- **Liniile 7–8:** constantele `X = 6` și `Y = 5`.
- **Liniile 11–13:** `CULOARE_DURATA = "black"`, `CULOARE_PULS = "red"`, `MARKER = "o"` pentru `X % 6 == 0`.
- **Linia 15:** `FISIER` indică `data.csv` din același director cu `plot_data.py`.
- **Liniile 18–25:** `citeste_date()` citește CSV-ul cu `pd.read_csv()` într-un `pandas.DataFrame` și normalizează numele coloanelor dacă apar în engleză.
- **Liniile 28–33:** `grafic_toate(df)` plotează toate cele 4 coloane (`Durata`, `Puls`, `MaxPuls`, `Calorii`).
- **Liniile 36–41:** `grafic_primele(df)` selectează primele `X` rânduri (`.head(X)`) pentru `Durata`, `Puls`, `Calorii` cu marker `"o"`.
- **Liniile 44–54:** `grafic_ultimele(df)` selectează ultimele `Y` rânduri (`.tail(Y)`) și plotează `Durata` (`black`, `"o"`) și `Puls` (`red`, `"o"`).
- **Liniile 57–63:** execuția directă citește datele, generează cele 3 grafice și apelează `plt.show()`.

### `problema2/gui.py` – bonificație interfață nativă (`tkinter`)

- **Liniile 1–5:** importă `tkinter` și configurează backend-ul `TkAgg` împreună cu `FigureCanvasTkAgg` și `NavigationToolbar2Tk`.
- **Linia 9:** încarcă `df = citeste_date()` o singură dată la pornire.
- **Liniile 14–25:** `arata(functie_grafic)` elimină canvas-ul/toolbar-ul anterior, generează noua figură, o închide în `pyplot` (`plt.close(fig)`) pentru a evita ferestrele duplicate și o randează în `zona_grafic`.
- **Liniile 28–47:** construiește fereastra principală, butoanele (`Toate valorile`, `Primele X valori`, `Ultimele Y valori`, `Iesire`) și pornește `fereastra.mainloop()`.

## Referințe bibliografice

- Cerința temei (`Tema1.v0.3.pdf`) și scheletul `employee.py`
- https://www.w3schools.com/python/pandas/default.asp – citire CSV și selecție rânduri/coloane în `pandas`
- https://www.w3schools.com/python/matplotlib_intro.asp – trasare grafice, culori și markeri în `matplotlib`
- https://www.w3schools.com/python/python_inheritance.asp – moștenire de clase și `super()` în Python
- https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html – testarea ieșirii standard cu `capsys` în `pytest`
- https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html – integrarea graficelor `matplotlib` în `tkinter`
- Link conversație asistent AI: <!-- adaugă aici link-ul share-uibil al conversației -->
- Repository GitHub (dacă este încărcat): <!-- adaugă aici URL-ul repository-ului GitHub -->
