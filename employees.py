from datetime import date


def details():
    # Ask for the employee details and send them back together
    name = input('Name: ')
    department = input('Department: ')

    start_text = input('Start date (YYYY-MM-DD): ')
    start_date = date.fromisoformat(start_text)

    # The end date is optional. If left blank, we use None (meaning "no value")
    end_text = input('End date (blank if active): ')
    if end_text == '':
        end_date = None
    else:
        end_date = date.fromisoformat(end_text)

    return name, department, start_date, end_date


def salary():
    # Ask for each salary part and send them back together
    basic = float(input('Basic: '))
    housing = float(input('Housing: '))
    transportation = float(input('Transportation: '))
    food = float(input('Food: '))
    return basic, housing, transportation, food


def add(cur):
    emp = int(input('Employee ID: '))

    # Save the employee details
    name, department, start_date, end_date = details()
    sql = '''INSERT INTO "tblEmp_details"
             ("Emp_Id","Name","Department","Date_Started","Date_End")
             VALUES (%s,%s,%s,%s,%s)'''
    cur.execute(sql, (emp, name, department, start_date, end_date))

    # Save the employee salary
    basic, housing, transportation, food = salary()
    sql = '''INSERT INTO "tblEmp_Salary"
             ("Emp_Id","Basic","Housing","Transportation","Food")
             VALUES (%s,%s,%s,%s,%s)'''
    cur.execute(sql, (emp, basic, housing, transportation, food))


def view(cur):
    search = input('Department filter (blank for all): ')

    limit = int(input('Maximum rows: '))
    if limit < 1:
        limit = 1

    sql = '''SELECT d.*, s."Basic", s."Housing", s."Transportation", s."Food"
             FROM "tblEmp_details" d
             LEFT JOIN "tblEmp_Salary" s USING ("Emp_Id")
             WHERE (%s = '' OR d."Department" ILIKE %s)
             ORDER BY d."Name", d."Emp_Id"
             LIMIT %s'''
    cur.execute(sql, (search, search, limit))

    # Print the column names as a header line
    names = []
    for column in cur.description: # displaying the culomns name with pipes
        names.append(column.name)
    print(' | '.join(names))

    # Print each row, one line per employee
    rows = cur.fetchall()
    for row in rows:
        values = []
        for item in row:
            values.append(str(item))
        print(' | '.join(values))


def update(cur):
    emp = int(input('Employee ID: '))

    # Check that the employee exists
    cur.execute('SELECT 1 FROM "tblEmp_details" WHERE "Emp_Id"=%s', (emp,))
    if not cur.fetchone():
        raise ValueError('Employee not found')

    choice = input('1. Details  2. Salary  3. Attendance: ')

    if choice == '1':
        name, department, start_date, end_date = details()
        sql = '''UPDATE "tblEmp_details"
                 SET "Name"=%s, "Department"=%s, "Date_Started"=%s, "Date_End"=%s
                 WHERE "Emp_Id"=%s'''
        cur.execute(sql, (name, department, start_date, end_date, emp))

    elif choice == '2':
        basic, housing, transportation, food = salary()
        # If the employee already has a salary row, update it.
        # If not, insert a new one.
        sql = '''INSERT INTO "tblEmp_Salary"
                 ("Emp_Id","Basic","Housing","Transportation","Food")
                 VALUES (%s,%s,%s,%s,%s)
                 ON CONFLICT ("Emp_Id") DO UPDATE SET
                 "Basic"=EXCLUDED."Basic",
                 "Housing"=EXCLUDED."Housing",
                 "Transportation"=EXCLUDED."Transportation",
                 "Food"=EXCLUDED."Food"'''
        cur.execute(sql, (emp, basic, housing, transportation, food))

    elif choice == '3':
        day = date.fromisoformat(input('Attendance date: '))
        action = input('1. Record/update  2. Delete: ')

        if action == '2':
            sql = '''DELETE FROM "tblEmp_Attendance"
                     WHERE "Emp_Id"=%s AND "Date"=%s'''
            cur.execute(sql, (emp, day))
        else:
            overtime = float(input('Overtime hours: '))
            absence = int(input('Absent (0 or 1): '))
            # If a record for that day exists, update it. If not, insert it.
            sql = '''INSERT INTO "tblEmp_Attendance"
                     ("Emp_Id","Date","Overtime","Absence")
                     VALUES (%s,%s,%s,%s)
                     ON CONFLICT ("Emp_Id","Date") DO UPDATE SET
                     "Overtime"=EXCLUDED."Overtime",
                     "Absence"=EXCLUDED."Absence"'''
            cur.execute(sql, (emp, day, overtime, absence))

    else:
        raise ValueError('Invalid choice')


def delete(cur):
    emp = int(input('Employee ID: '))
    answer = input('Delete employee, salary and attendance? (yes/no): ')

    if answer.lower() == 'yes':
        cur.execute('DELETE FROM "tblEmp_details" WHERE "Emp_Id"=%s', (emp,))
        print('Employees deleted:', cur.rowcount)
