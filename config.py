import os
import psycopg2

WORKING_DAYS = 22
DAILY_HOURS = 8


def calculate(basic, transportation, food, overtime, absence):
    # Work out each amount one step at a time
    overtime_rate = basic / WORKING_DAYS / DAILY_HOURS
    gross = basic + transportation + food
    absent_rate = gross / WORKING_DAYS
    overtime_pay = overtime * overtime_rate
    deduction = absence * absent_rate
    net_salary = gross + overtime_pay - deduction

    # Put everything in a dictionary (name -> value) and send it back
    result = {}
    result['gross'] = gross
    result['overtime_rate'] = overtime_rate
    result['absent_rate'] = absent_rate
    result['overtime_pay'] = overtime_pay
    result['deduction'] = deduction
    result['net_salary'] = net_salary
    return result


def connect():
    # Connect to PostgreSQL. os.getenv('NAME', 'default') reads an environment
    # variable, and uses the default value if the variable is not set.
    host = os.getenv('PGHOST', 'localhost')
    port = os.getenv('PGPORT', '5432')
    database = os.getenv('PGDATABASE', 'Payroll_System')
    user = os.getenv('PGUSER', 'postgres')
    password = "Galaxia123"

    conn = psycopg2.connect(host=host, port=port, dbname=database,
                            user=user, password=password)

    try:
        cur = conn.cursor()

        # Find schema.sql in the same folder as this file and read it
        folder = os.path.dirname(os.path.abspath(__file__)) # in the active folder
        schema_path = os.path.join(folder, 'schema.sql')
        schema_file = open(schema_path)
        sql = schema_file.read()
        schema_file.close()

        # Run the SQL (creates the tables if needed) and save the changes
        cur.execute(sql)
        conn.commit()
        cur.close()
    except Exception:
        # If anything fails, undo, close the connection, and show the error
        conn.rollback()
        conn.close()
        raise

    return conn
