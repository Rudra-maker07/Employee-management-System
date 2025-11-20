
📘Employee Information System (Python Project)

This project is a "console-based Employee Information System" built in Python.
It allows users to add, delete, update, search, and view employee records.
All employee data is stored persistently using **Python’s pickle module**.

---

## 🚀 **Features**

* ➕ Add new employees
* 🗑️ Delete existing employees
* ✏️ Update employee salary and company
* 🔍 Search for an employee by number
* 👁️ View a single employee
* 📋 View all employees
* 💾 Records stored in a binary file (`empproj.data`) using pickle
* 🧹 Input validation for names using custom exceptions

---

## 📂 **Project Structure**

```
Employee Information System/
│
├── EmployeeMainProject.py       # Main driver program
├── EmpMenu.py                   # Prints menu
│
├── EmployeeAdd.py               # Add employee
├── EmployeeDelete.py            # Delete employee
├── EmployeeUpdate.py            # Update employee
├── EmployeeSearch.py            # Search employee
├── EmployeeView.py              # View single / all employees
│
├── empproj.data                 # Binary file storing records
└── Namevalidation/              # Custom validation modules (used by Addemployee)
```

---

## 🛠️ **Technologies Used**

* Python 3
* Pickle (for file serialization)
* Custom exceptions for name validation

---

## ▶️ **How to Run**

1. Make sure all `.py` files are in the same folder.
2. Ensure your validation modules (`NameValidation.py`, `NameExcept.py`) are correctly placed in the path used in `EmployeeAdd.py`.
3. Run the main program:

```bash
python EmployeeMainProject.py
```

4. Use the on-screen menu to choose operations.

---

## 📄 **Data Format**

Each employee record is stored as:

```
[empno, empname, empsalary, companyname]
```

Example:

```
[101, "Ravi", 45000.0, "Infosys"]
```

---

## 💡 **Modules Overview**

### `EmployeeMainProject.py`

* Acts as the main controller.
* Imports all modules and runs the menu loop.

### `EmployeeAdd.py`

* Adds employee data after validating name.
* Checks for duplicate employee numbers.
* Saves records using pickle.

### `EmployeeDelete.py`

* Deletes an employee after searching by number.

### `EmployeeUpdate.py`

* Updates salary and company for an existing employee.

### `EmployeeView.py`

* `viewemployee()` → Shows a specific employee
* `viewallemployee()` → Displays all employee records

### `EmployeeSearch.py`

* Searches for employee existence by number.

### `EmpMenu.py`

* Prints the application menu.

---

## 📑 **Future Enhancements**

* Convert the project into a GUI (Tkinter / PyQt)
* Switch from pickle to a real database (SQLite / MySQL)
* Add input validation for numbers & salary format
* Improve exception handling

---

## 🤝 **Contributing**

Feel free to fork the repository and submit pull requests.

---

If you'd like, I can also:
✅ Generate a **cleaner version**
✅ Add badges, screenshots, or a project banner
✅ Format it in **GitHub-ready Markdown** with emojis

Just tell me!
