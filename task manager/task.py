class TaskManagement:
    def __init__(self):
        self.task_list = []


    def add_task(self,task):
        self.task_list.append(task)
        print(f"task added successfully : {task}")


    def view_tasks(self):
        for t in self.task_list:
            print(f"- {t}")
        