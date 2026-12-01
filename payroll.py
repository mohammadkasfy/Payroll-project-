from datetime import date
from config import calculate


def run(cur):
    emp = int(input('Employee ID: '))
    month_text = input('Month (YYYY-MM): ')

    # First day of the chosen month
    start = date.fromisoformat(month_text + '-01')

    # First day of the NEXT month (December rolls over to January of next year)
    if start.month == 12:
        end = date(start.year + 1, 1, 1)
    else:
        end = date(start.year, start.month + 1, 1)

    # Get the employee's salary and the month's total overtime and absences
    sql = '''SELECT d."Name", s."Basic", s."Transportation", s."Food",
             COALESCE(SUM(a."Overtime"), 0), COALESCE(SUM(a."Absence"), 0)
             FROM "tblEmp_details" d
             JOIN "tblEmp_Salary" s USING ("Emp_Id")
             LEFT JOIN "tblEmp_Attendance" a
                 ON a."Emp_Id" = d."Emp_Id" AND a."Date" >= %s AND a."Date" < %s
             WHERE d."Emp_Id" = %s
             GROUP BY d."Name", s."Basic", s."Transportation", s."Food"'''
    cur.execute(sql, (start, end, emp))

    row = cur.fetchone()
    if not row:
        raise ValueError('Employee or salary not found')

    name = row[0]
    basic = row[1]
    transportation = row[2]
    food = row[3]
    overtime = row[4]
    absence = row[5]

    result = calculate(basic, transportation, food, overtime, absence)

    print('Payroll:', name, '|', start.strftime('%Y-%m'))
    print('Overtime hours:', overtime) # Added
    print('Absence hours:', absence) # Added
    for key in result:
        print(f'{key}: {result[key]:.2f}')