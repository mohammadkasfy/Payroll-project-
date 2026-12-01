import psycopg2
from config import connect
import employees
import payroll


def main():
    try:
        conn = connect()
    except psycopg2.Error as e:
        print('Database connection failed:', e)
        return

    print('Connected to Payroll_System')

    # Match each menu choice to the function that should run
    actions = { '1': employees.add, '2': employees.view, '3': employees.update, '4': employees.delete, '5': payroll.run,    }

    try:
        while True:
            print('\n1. Add Employee')
            print('2. View Employee Details')
            print('3. Update Information/Attendance')
            print('4. Delete Employee')
            print('5. Calculate Payroll')
            print('6. Exit')
            choice = input('Choose: ')

            if choice == '6':
                break

            if choice not in actions.keys():
                print('Invalid choice')
                continue

            cur = conn.cursor()
            try:
                # Run the chosen function, then save the changes
                actions[choice](cur)
                conn.commit()
                print('Operation completed.')
            except (ValueError, psycopg2.Error) as e:
                # Something went wrong: undo any changes and show the error
                conn.rollback()
                print('Error:', e)
            finally:
                cur.close()
    finally:
        conn.close()


if __name__ == '__main__':
    main()