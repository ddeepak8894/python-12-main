import mysql.connector


class DeptDao:
    def __init__(self):
        self.con = mysql.connector.connect(
            host="localhost",       # mysql server name/ip addr
            port=3306,              # default port
            user="root",            # mysql username
            password="nilesh",      # mysql password
            database="test"         # mysql database/schema
        )

    def __del__(self):
        self.con.close()

    def find_all(self):
        cur = self.con.cursor()
        sql = "SELECT * FROM dept"
        cur.execute(sql)
        dept_list = cur.fetchall()
        cur.close()
        return dept_list

    def find_by_id(self, id):
        cur = self.con.cursor()
        sql = "SELECT * FROM dept WHERE deptno=%s"
        cur.execute(sql % (id,))
        dept_list = cur.fetchall()
        result = None
        if len(dept_list) > 0:
            result = dept_list[0]
        cur.close()
        return result


dao = DeptDao()
deptlist = dao.find_all()
print("All Dept List:")
for (deptno, dname, loc) in deptlist:
    print(f"|{deptno:5}|{dname:15}|{loc:20}|")


deptno = int(input("enter deptno to find: "))
dept = dao.find_by_id(deptno)
if dept:
    print("Found :", dept)
else:
    print("Dept Not Found.")

