import sys
import pickle
sys.path.append("C:\\Users\\RUDRA\\PycharmProjects\\Exceptoin\\Namevalidation")
from NameValidation import validatename
from NameExcept import ZeroNameLengthError, SpaceError,InValidNameError
def isunique(lst):
    with open("empproj.data", "rb") as fp:
        records=[]
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
        found=True
        for record in records:
            if record[0]==lst[0]:
                found=False
                break
        return found

def Addemployee():
    with open("empproj.data", "ab") as fp:
        while (True):
            try:
                 print("*" * 50)
                 empno = int(input("Enter Employee No: "))
                 name = input("Enter Employee Name: ")
                 empname=validatename(name)
                 empsal = float(input("Enter Employee Salary: "))
                 company = input("Enter Employee Company: ")
                 empcompany=validatename(company)
                 print("*" * 50)
                 lst = list()
                 lst.append(empno)
                 lst.append(empname)
                 lst.append(empsal)
                 lst.append(empcompany)
                 if(isunique(lst)):
                     pickle.dump(lst, fp)
                     print("\tEmployee Data Saved as Record in File Sucessfully")
                 else:
                     print("\tEmployee Number alerady exist-try with Unique Emp Number")
                 print("-" * 50)
                 ch = input("Do you want to continue(yes/no): ")
                 if ch.lower() == "no":
                     print("Thx for using")
                     break
            except ValueError:
                print("DONT ENTER ALNUMS STR AND SYMBOLS FOR EMPLOYEE NO AND SALARY")
            except ZeroNameLengthError:
                print("ENTER UR NAME--TRY AGAIN")
            except SpaceError:
                print("DONT ENTER SPACES---TRY AGAIN")
            except InValidNameError:
                print("DONT ENTER INVALENT NAME--TRY AGAIN")



