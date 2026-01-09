class StudentRegistry:
    current_user_role = "User"

    def __init__(self):
        self.students = []

    def admin_only(func):
        def wrap(self,*args,**kwargs):
            if StudentRegistry.current_user_role == "admin":
                return func(self,*args,**kwargs)
            else:
                print("access denied pls contact admin to do this")
        return wrap

    @admin_only
    def add_grade(self, student_name,score,marks_added_by):
        self.students.append((student_name,score,marks_added_by))
        print(f"student grade added successfull!!")


    def view_grade(self):
        for record in self.students:
            student_name,score,_ = record
            print(f"Name -> {student_name} : Score => {score}")





    
        
        