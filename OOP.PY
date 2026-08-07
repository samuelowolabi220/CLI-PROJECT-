#EXERCISE1
class School:
    # def __init__(self, students):
    #     self.students = students

    def show_details(self,students):
        self.students=students
        print("your name is ::",students)

    def show_score(self, score):
        self.score=score
        print("your score, score")

    def course_registration(self, course):
        self.course=course
        print(" your registered courses", course)

    
#linking objects to class 
#sch1=School()
#sch1.show_details("samuel")
#o#bject to check score
#sch1.show_score(66)
#object  to check course registration
#sch1.course_registration("mathematics")




#Banking sysytem 
class Bank:
    def deposit(self,amount):
        self.amount=amount
        self.bal+=amount
        print(amount, "is successful deposited")
        #print(amount+bal)

    def balance (self,bel):
        print("your balance::", self.bal) 

c1=Bank()
c1.balance(66)
c1.deposit(50)        