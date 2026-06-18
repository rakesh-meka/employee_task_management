from database import connect_db

from employee import *

from task import *


conn = connect_db()


while True:

    print("\n===== MENU =====")

    print("1.Add Employee")

    print("2.View Employees")

    print("3.Add Task")

    print("4.View Tasks")

    print("5.Update Task")

    print("6.Delete Task")

    print("7.Exit")


    choice = input(

        "\nEnter choice: "

    )


    if choice == "1":

        add_employee(conn)


    elif choice == "2":

        view_employees(conn)


    elif choice == "3":

        add_task(conn)


    elif choice == "4":

        view_tasks(conn)


    elif choice == "5":

        update_task(conn)


    elif choice == "6":

        delete_task(conn)


    elif choice == "7":

        conn.close()

        break


    else:

        print("Invalid choice")