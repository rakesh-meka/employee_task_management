# Employee Task Management System

A simple command-line based Employee Task Management System built using Python and SQLite. This project was created to practice Python programming, database integration and modular application design.

The application allows users to manage employee records and assign tasks through an interactive CLI (Command Line Interface).

## Project Overview

This project simulates a basic internal task management tool that could be used by a company to manage employees and their assigned tasks.

Employee details and task information are stored in an SQLite database, making the data persistent even after closing the application.

## Features

* Add new employees
* View all employees
* Create and assign tasks to employees
* View all tasks
* Update task status
* Delete tasks
* Persistent data storage using SQLite
* Interactive command-line interface

## Tech Stack

* Python
* SQLite
* Git & GitHub
* VS Code

## Project Structure

```text
employee_task_manager/

├── main.py
├── database.py
├── employee.py
├── task.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. The application starts from `main.py`.
2. `database.py` creates the SQLite database and required tables.
3. `employee.py` handles employee-related operations.
4. `task.py` handles task-related operations.
5. Users interact with the application through a menu-driven CLI.

## Database Tables

### Employees

* id
* name
* department

### Tasks

* id
* title
* status
* employee_id

## Installation

Clone the repository:

```bash
git clone https://github.com/rakesh-meka/employee_task_management.git
```

Move into the project folder:

```bash
cd employee_task_management
```

(Optional) Create and activate a virtual environment:

```bash
python -m venv venv

.\venv\Scripts\activate
```

Run the application:

```bash
python main.py
```

## Sample Workflow

```text
1. Add Employee

Enter employee name: Rakesh

Enter department: Analytics

Employee added successfully

2. View Employees

ID:1 | Name:Rakesh | Department: Analytics

3. Add Task

Enter task title: Build Dashboard

Assign employee id: 1

Task created successfully

4. Update Task 

5. Delete Task
```

## Learning Outcomes

Through this project, I practiced:

* Python modular programming
* Working with SQLite databases
* CRUD operations
* Organizing code into multiple files
* Building interactive CLI applications
* Version control using Git and GitHub

## Future Improvements

* Search employees
* Filter tasks by status
* Add login functionality
* Export reports to CSV
* Build a web version using Flask or FastAPI

```
```
