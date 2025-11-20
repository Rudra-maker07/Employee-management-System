#EmployeeUpdate.py<---Module Name
import pickle
def updateemployee():
    with open("empproj.data","rb") as fp:
        records=[]
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
#accept employee number for Updating Other deatils
    found=False
    empno=int(input("Enter Employee Number u want to update: "))
    for index in range(len(records)):
        if records[index][0] == empno:
            found=True
            recindex=index
            break
    # Update the records if the empno found
    if found:
        empnewsal=float(input("Enter Employee Salary u want to update: "))
        empnewcomp=input("Enter Employee Company u want to update: ")
        records[recindex][2]=empnewsal
        records[recindex][3]=empnewcomp
        # Place the records from main memory into the file of secondary memory
        with open("empproj.data","wb") as fp:
            for record in records:
                pickle.dump(record,fp)
        print("Employee details updated Successfully---Verify")
    else:
        print("Employee details not found")


