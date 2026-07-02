from employee import Employee
from database import create_table, add_employee, get_all_employees, search_employee, update_employee, delete_employee

def main():

    create_table()

    
    while True:
        print("\n====== Employee Management System ======")
        print("1.Add Employee")
        print("2.View Employee")
        print("3.Search Employee")
        print("4.Update Employee")
        print("5.Delete Employee")
        print("6.exit")

        choice=input("Enter your choice:")

        if choice == "1":
             try:
                emp_id=int(input("Enter Employee ID:"))
             except ValueError:
                print("Employee ID must be a number ")
                continue

             name=input("Enter Name:")
             department=input("Enter Department:")
             try:
                salary=float(input("Enter Salary:"))
             except ValueError:
                 print("Salary must be a number")
                 continue

             employee=Employee(emp_id, name, department, salary)
             #employee_list.append(employee)
             if add_employee(employee):
                print("Employee Added Successfully")
             else:
                print("Employee ID already exists.")

        elif choice == "2":

            Employees=get_all_employees()
            if len(Employees) == 0:
                print("No Employee found")

            else:

                for employee in Employees:
                    print(f"Employee ID : {employee[0]}")
                    print(f"Name        : {employee[1]}")
                    print(f"Department  : {employee[2]}")
                    print(f"salary      : {employee[3]}")
                    print()
                    

        elif choice == "3":
            search_id=int(input("Enter Employee Id to search:"))
            employee=search_employee(search_id)
            if employee:
                print(f"Employee ID : {employee[0]}")
                print(f"Name        : {employee[1]}")
                print(f"Department  : {employee[2]}")
                print(f"salary      : {employee[3]}")
                

            else:
                print("Employee ID not found")

        elif choice == "4":

            update_id=int(input("Enter Employee Id to update:"))
            employee=search_employee(update_id)
            if employee:
                name=input("Enter New Name:")
                department=input("Enter New Department:")
                salary=float(input("Enter New salary:"))
                update_employee(update_id, name, department, salary)
                print("Employee updated successfully")

            else:
                print("employee id not found to update")

        elif choice == "5":

            delete_id=int(input("Enter Employee Id to delete:"))
            employee=search_employee(delete_id)
            if employee:
                delete_employee(delete_id)
                print("Employee deleted successfully")

            else:
                print("employee id not found to delete")

        elif choice == "6":        
            print("Thank You!")
            break

        else:
            print("Invalid choice. Please try again")

    

if __name__ == "__main__":
    main()