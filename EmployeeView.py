#EmployeeView.py<--Module Name
import pickle
def viewemployee():
    with open("empproj.data", "rb") as fp:
        records=[]
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    found=False
    empno=int(input("Enter employee number to view: "))
    for record in records:
        if (record[0] == empno):
            rec = record
            found = True
            break
    print("-" * 50)
    if (found):
        print("\tEmployee number={}".format(rec[0]))
        print("\tEmployee Name={}".format(rec[1]))
        print("\tEmployee Salary={}".format(rec[2]))
        print("\tEmployee Comp Name={}".format(rec[3]))
    else:
        print("\t{} Employee number not found".format(empno))
    print("-" * 50)

def viewallemployee():
    with open("empproj.data", "rb") as fp:
        print("\tEMPNO\tEMP-NAME\tSAL\tCOMPANY-NAME")
        while (True):
            try:
                record = pickle.load(fp)
                for val in record:
                   print("\t{}".format(val), end="  ")
                print()
            except EOFError:
                break
