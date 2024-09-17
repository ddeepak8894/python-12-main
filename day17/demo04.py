import mysql.connector


# with statement is associated with contextmanager.
# context manager can be created in one of the following ways.
#   1. function() with @contextmanager decorator
#   2. class with __enter__() and __exit__() method     ***
class DeptDao:
    def __init__(self, conf):
        self.__conf = conf
        self.__con = None

    # auto called at the start of "with" block
    def __enter__(self):
        self.open()
        print("DeptDao Connection is opened...")
        return self

    # auto called at the end of "with" block
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
        print("DeptDao Connection is closed...")

    def open(self):
        self.__con = mysql.connector.connect(**self.__conf)

    def close(self):
        self.__con.close()

    def find_all(self):
        with self.__con.cursor() as cur:
            cur.execute("SELECT * FROM dept")
            return cur.fetchall()


db_conf = {
  "host": "localhost",
  "port": 3306,
  "user": "root",
  "password": "nilesh",
  "database": "test"
}
try:
    # dao = DeptDao(db_conf)
    # dao.open()
    with DeptDao(db_conf) as dao:
        dept_list = dao.find_all()
        for dept in dept_list:
            print(dept)
    # dao.close() auto called when "with" is complete
except Exception as e:
    print("Error Occurred :", e)
