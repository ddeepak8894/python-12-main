
# Multiple Inheritance
#   Multiple base classes and Single derived class

class BackendDev:
    def __init__(self, db):
        self.__db = db

    def display_backend(self):
        print(f"Backend Dev: DB = {self.__db}")

    def code(self):
        print(f"Coding SQL in {self.__db}")


class FrontendDev:
    def __init__(self, lang):
        self.__lang = lang

    def display_frontend(self):
        print(f"Frontend Dev: Lang = {self.__lang}")

    def code(self):
        print(f"Coding GUI in {self.__lang}")


class FullStackDev(BackendDev, FrontendDev):
    def __init__(self, db, lang):
        BackendDev.__init__(self, db)
        FrontendDev.__init__(self, lang)

    def display_fullstack(self):
        BackendDev.display_backend(self)
        FrontendDev.display_frontend(self)


dev1 = FullStackDev("MySQL", "HTML, JS")
dev1.display_fullstack()
dev1.code() # if method is inherited from multiple base classes, it will call method from the first base class
