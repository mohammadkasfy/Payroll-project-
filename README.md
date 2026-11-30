Project Overview:
The Payroll System is a Python-based database project that uses PostgreSQL to manage employee information, salaries, attendance, and monthly payroll calculations. The system provides a menu-driven interface that allows the user to perform different operations through the terminal.

To execute the programm, run the "main.py" file.

1. "config.py":

This file contains the database connection settings and payroll calculation formulas. It establishes a connection between Python and PostgreSQL using the psycopg2 library. It also reads and executes the schema.sql file to create the required database tables.
The file defines the number of working days as 22 and daily working hours as 8. These values are used to calculate:
  -Overtime rate
  -Gross salary
  -Absence rate
  -Overtime payment
  -Absence deductions
  -Net salary
The calculated values are stored in a dictionary and returned to the payroll module.

2. "employees.py"

This file is responsible for managing employee information, salaries, and attendance records in the database.
The main functions included in this file are:
  -details() – Collects employee names, departments, starting dates, and ending dates.
  -salary() – Collects basic salary, housing, transportation, and food allowances.
  -add() – Adds a new employee and their salary information to the database.
  -view() – Displays employee information with department filtering and a maximum row limit.
  -update() – Updates employee details, salary information, and attendance records.
  -delete() – Deletes an employee and their associated salary and attendance records after confirmation.
The file uses SQL queries to insert, retrieve, update, and delete records from the database.

3. "main.py"

This file is the main entry point of the project. It connects to the PostgreSQL database and displays the main menu in the terminal.
The menu consists of six options:

  -Add Employee
  -View Employee Details
  -Update Information/Attendance
  -Delete Employee
  -Calculate Payroll
  -Exit
Depending on the selected option, the program calls the corresponding function from the employee or payroll module.
The file also handles errors, commits successful database operations, rolls back unsuccessful operations, and closes the database connection when the program ends.

4. "payroll.py"

This file is responsible for calculating the monthly payroll of an employee based on the employee ID and selected month.
It retrieves the employee's salary information, total overtime hours, and total absences from the database using SQL joins.
The retrieved information is passed to the calculate() function in config.py, which calculates the gross salary, overtime payment, deductions, and final net salary.
The payroll results are then displayed in the terminal with monetary values rounded to two decimal places.

5. "schema.sql"
This file defines the structure of the PostgreSQL database. It creates three main tables:
  -Table
  -Description
  -tblEmp_details
  -Stores employee IDs, names, departments, starting dates, and ending dates.
  -tblEmp_Salary
  -Stores basic salaries, housing, transportation, and food allowances.
  -tblEmp_Attendance

Stores attendance dates, overtime hours, and absence records.
The file uses primary keys and foreign keys to establish relationships between the tables.
It also includes constraints to prevent invalid data, such as negative salaries, negative overtime hours, and invalid absence values.
The ON DELETE CASCADE feature automatically removes related salary and attendance records when an employee is deleted.

6. "requirements.txt"

This file contains the external Python library required to run the project.
The project uses "psycopg2-binary" to establish communication between Python and PostgreSQL. The required version is 2.9 or higher, but below version 3.
The dependency can be installed using the following command:
  -pip install -r requirements.txt

7.  Setup
 -Create a PostgreSQL database named `Payroll_System`.
 -Put all the project files, including `schema.sql`, in the same folder.
 -Open `config.py` and set your database password in the `connect()` function.


  


