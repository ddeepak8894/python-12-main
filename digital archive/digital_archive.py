class Member:
    def __init__(self,name,join_date):
        self.profile=(name,join_date)
        self.borrow_list=[]

    def borrow_book(self,title,isbn):
        book_record=(title,isbn)
        self.borrow_list.append(book_record)
        print(f"Book added successfullu=> {title}")



class Library:
    def __init__(self):
        self.members={}

    def add_member(self,member_id,name,date):
        self.members[member_id]=Member(name,date)

    def show_member_report(self,member_id):
        member=self.members.get(member_id)
        if not member:
            print("Member not found")
            return

        name,date=member.profile
        print(f"\n-- Report for {name} Joined=> {date}")

        if not member.borrow_list:
            print(f"No book borrowed")
        else:
            for i, (title,isbn) in enumerate(member.borrow_list,1):
                print(f"{i} {title} {isbn}")
            
        