#import moudle
#print (moudle. add (5,6))



#function for checking temperature
def temp_check(temp):
    if temp > 30:
        print(  "It's hot dont wear cloth")
    elif temp < 10:
        print ("It's cold wear cloth oh ")
    else:
        print ("It's moderate do what you like ")

temperature = int (input("Enter temperature: "))
temp_check(temperature)