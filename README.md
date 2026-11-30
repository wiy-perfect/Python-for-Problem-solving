# Python for Problem Solving

Command-line Python programs I wrote while working through the *Python for Problem Solving* course. Each one takes a real situation (an airport check-in desk, a bus ticket office, a university portal) and models it in code.

They are listed roughly from first to most advanced, so you can follow how my Python grew from `print` statements to classes, dataclasses and enums.

## Projects

| Program | What it does | Python concepts |
|---|---|---|
| [`check_in_and _boarding_management_system.py`](check_in_and%20_boarding_management_system.py) | Kotoka Airport check-in and boarding system: passenger check-in, baggage charges, eligibility and security checks, boarding groups, daily statistics and flight summary | Classes, `@dataclass`, `Enum`, type hints |
| [`airport_checking_boarding_management_system.py`](airport_checking_boarding_management_system.py) | First, procedural version of the airport system (the OOP file above is the rewrite) | Menu loops, functions, `try/except` |
| [`travel_fare_calculator_and_trip_planner.py`](travel_fare_calculator_and_trip_planner.py) | Swift Travels Ghana fare calculator: books trips between cities, applies child/senior/VIP pricing, issues ticket numbers and reports daily revenue | `while` menus, functions, running totals, f-string formatting |
| [`student_scholarship_eligibility_checker.py`](student_scholarship_eligibility_checker.py) | Checks a student against age, average score, attendance and discipline rules (full project: [python-scholarship-checker](https://github.com/wiy-perfect/python-scholarship-checker)) | Lists, conditionals, boolean logic |
| [`calculator_portal.py`](calculator_portal.py) | UG grade calculator: create an account, log in with 3 attempts, then convert an exam score to a letter grade | `for…else`, input validation, grade bands |
| [`ug_student_registration_portal.py`](ug_student_registration_portal.py) | University of Ghana registration form that collects and prints a student profile | Input handling, string formatting |
| [`restaurant_receipt.py`](restaurant_receipt.py) | Prints a formatted restaurant receipt | `print`, f-strings |
| [`my_introduction.py`](my_introduction.py) | My first program: a short introduction | `print` |

## Running a program

You need Python 3.10 or newer. No extra packages are required.

```bash
git clone https://github.com/wiy-perfect/Python-for-Problem-solving.git
cd Python-for-Problem-solving
python "check_in_and _boarding_management_system.py"
```

Every program is interactive and runs in the terminal.

## Screenshots

![Sample output](Screenshot%202026-08-03%20220858.png)
![Sample output](Screenshot%202026-08-03%20220938.png)
