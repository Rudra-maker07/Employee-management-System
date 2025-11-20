#EmployeeMainProject.py<-----Main Project
from EmpMenu import menu
from EmployeeAdd import Addemployee
from EmployeeSearch import searchemployee
from EmployeeUpdate import updateemployee
from EmployeeView import viewallemployee, viewemployee
from EmployeeDelete import deleteemployee
while(True):
    try:
        menu()
        ch=int(input("Enter your choice: "))
        match(ch):
            case 1:
                Addemployee()
            case 2:
                deleteemployee()
            case 3:
                updateemployee()
            case 4:
                viewemployee()
            case 5:
                viewallemployee()
            case 6:
                searchemployee()
            case 7:pass
            case _:
                print("Invalid Choice")
    except ValueError:
        print("DONT ENTER ALNUMS STR AND SYMBOLS FOR CHOICE--TRY AGAIN")




