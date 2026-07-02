import sqlite3

def get_connection():
    return sqlite3.connect("employee.db")

def create_table():
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS Employees(emp_id INTEGER PRIMARY KEY, name TEXT, department TEXT, salary REAL)""")
    connection.commit()
    connection.close()

def add_employee(employee):
    connection=get_connection()
    cursor=connection.cursor()
    try:
        cursor.execute(""" INSERT INTO Employees(emp_id, name, department, salary) VALUES(?, ?, ?, ?)""",(
                   employee.emp_id,
                   employee.name,
                   employee.department,
                   employee.salary
    ))
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close() 

def get_all_employees():
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM Employees")
    Employees=cursor.fetchall()
    connection.close()   
    return Employees

def search_employee(emp_id):
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM Employees where emp_id= ?", (emp_id, ))
    Employees=cursor.fetchone()
    connection.close()   
    return Employees

def update_employee(emp_id, name, department, salary):
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("""UPDATE Employees SET name=?, department=?, salary=? WHERE emp_id=?""",
                   (name, department, salary, emp_id))
    connection.commit()
    connection.close()   

def delete_employee(emp_id):
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute("DELETE FROM Employees where emp_id= ?", (emp_id, ))
    connection.commit()
    connection.close()   
   


