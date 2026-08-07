#def simple_intrest(p,r,t):
 #   print("The simple intrest::", (p*r*t)/100)
#simple_intrest(6000,)

#def remark(score):
    #if score >=50:
    #    print("passed")
   #      print("Failed")
#mark=int(input("Enter your score; "))        
#remark(mark)

#def result(exam,ca):
 ##      print("you are excellent")
   # else:
    #    print("you are good")
#result(36,30)

def beepee(systolic, diastolic):
    if systolic>=120 and diastolic > 80:
        print("you have high blood pressure")
    elif systolic>=100 and diastolic>=60:
        print("your bp is medium")
    elif systolic>=80 and diastolic>=40:
        print("normal blood pressure")
    elif systolic>=60 and diastolic>=20:
        print ("your blood is low")
    else:
        print ("your bp is not normal")
beepee(2,5)