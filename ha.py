

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
state = input("Enter your state: ")
lga = input("Enter your LGA: ")
course = input("Enter your course: ")


with open("name.txt", "w") as file:
    file.write("First Name: {first_name}\n")
    file.write("Last Name: {last_name}\n")
    file.write("State: {state}\n")
    file.write("LGA: {lga}\n")
    file.write("Course: {course}\n")

print("\nData saved successfully!")


print("\nContents of name.txt:")
with open("name.txt", "r") as file:
    print(file.read())
