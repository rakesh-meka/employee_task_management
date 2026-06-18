def add_task(conn):

    cursor = conn.cursor()

    title = input(
        "Enter task title: "
    )

    employee_id = input(
        "Employee id: "
    )

    cursor.execute(

        """
        INSERT INTO tasks

        (title,status,employee_id)

        VALUES(?,?,?)
        """,

        (title, "Pending", employee_id)

    )

    conn.commit()

    print("Task added")


def view_tasks(conn):

    cursor = conn.cursor()

    cursor.execute("""

    SELECT

    tasks.id,

    tasks.title,

    tasks.status,

    employees.name

    FROM tasks

    LEFT JOIN employees

    ON tasks.employee_id=employees.id

    """)

    tasks = cursor.fetchall()

    if not tasks:

        print("No tasks found")

        return

    for task in tasks:

        print(task)


def update_task(conn):

    cursor = conn.cursor()

    task_id = input("Task id: ")

    status = input("Status: ")

    cursor.execute(

        """
        UPDATE tasks

        SET status=?

        WHERE id=?
        """,

        (status, task_id)

    )

    conn.commit()

    print("Task updated")


def delete_task(conn):

    cursor = conn.cursor()

    task_id = input("Task id: ")

    cursor.execute(

        """
        DELETE FROM tasks

        WHERE id=?
        """,

        (task_id,)

    )

    conn.commit()

    print("Task deleted")