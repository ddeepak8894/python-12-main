import mysql.connector


def create_connection():
    con = mysql.connector.connect(
        host="localhost",       # mysql server name/ip addr
        port=3306,              # default port
        user="root",            # mysql username
        password="nilesh",      # mysql password
        database="test"         # mysql database/schema
    )
    return con


def find_all_dept():
    con = create_connection()
    cur = con.cursor()
    sql = "SELECT * FROM dept"
    cur.execute(sql)
    dept_list = cur.fetchall()
    print("dept_list type ,", type(dept_list)) # list of tuple
    for dept in dept_list:
        (deptno, dname, loc) = dept
        print(f"|{deptno:5}|{dname:20}|{loc:20}|")
        # print(dept)

    cur.close()
    con.close()


# find_all_dept()


def find_emp_by_job1():
    job = input("enter job: ")
    con = create_connection()
    cur = con.cursor()
    sql = f"SELECT * FROM emp WHERE job='{job}'"
    print("SQL :", sql)
    cur.execute(sql)
    emp_list = cur.fetchall()
    for emp in emp_list:
        print(emp)
    cur.close()
    con.close()


# find_emp_by_job1()


def find_emp_by_job2():
    job = input("enter job: ")
    con = create_connection()
    cur = con.cursor()
    sql = "SELECT * FROM emp WHERE job=%s"
    cur.execute(sql, (job,)) # safe query parameters
    emp_list = cur.fetchall()
    for emp in emp_list:
        print(emp)
    cur.close()
    con.close()


# find_emp_by_job2()


def add_dept():
    deptno = int(input("enter deptno: "))
    dname = input("enter deptname: ")
    dloc = input("enter deptloc: ")
    con = create_connection()
    cur = con.cursor()
    sql = "INSERT INTO dept(deptno, dname, loc) VALUES(%s, %s, %s)"
    cur.execute(sql, (deptno, dname, dloc)) # safe query parameters
    print("dept saved")
    con.commit() # must be done after DML operations (INSERT, UPDATE or DELETE)
    cur.close()
    con.close()


add_dept()
