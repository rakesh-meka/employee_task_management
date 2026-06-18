def add_employee(conn):

    cursor = conn.cursor()

    name = input("Enter employee name: ")

    department = input("Enter department: ")

    cursor.execute(
        "INSERT INTO employees(name,department) VALUES (?,?)",

        (name, department)

    )

    conn.commit()

    print("Employee added successfully")


def view_employees(conn):

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees"
    )

    employees = cursor.fetchall()

    if not employees:

        print("No employees found")

        return

    for emp in employees:

        print(
            f"ID:{emp[0]} | Name:{emp[1]} | Department:{emp[2]}"
        )