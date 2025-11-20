#EmployeeSearch.py<---Module Name
import pickle
def searchemployee():

    with open("empproj.data", "rb") as fp:
        records = []
        while (True):
            try:
                record = pickle.load(fp)
                records.append(record)
            except EOFError:
                break
        found = False
        empno=int(input("Enter Employee Number To Search: "))
        for record in records:
            if record[0]==empno:
                found=True
                break
        print("-" * 50)
        if (found):
            print("\t EMPLOYEE FOUND AND VALID")
        else:
            print("\t EMPLOYEE NOT FOUND AND IN-VALID")
            print("-" * 50)


