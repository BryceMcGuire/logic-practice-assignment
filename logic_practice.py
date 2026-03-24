# Name: Bryce McGuire
# Date: 03/22/2026

#1 Basic Selection Structure

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

#2 Relational Comparison Operators

first_num = float(input("Type in the first number: "))
second_num = float(input("Type in the second number: "))

print("Are the numbers equal?", first_num == second_num)
print("Are the numbers not equal?", first_num != second_num)
print("Is the first number less than the second?", first_num < second_num)
print("Is the first number greater than the second?", first_num > second_num)
print("Is the first number less than or equal to the second?", first_num <= second_num)
print("Is the first number greater than or equal to the second?", first_num >= second_num)

#3 AND Logic

test_score = float(input("Enter your exam score: "))
attendance_rate = float(input("Enter your attendance rate (%): "))

if test_score >= 70 and attendance_rate >= 80:
    print("Status: PASS")
else:
   print("Status: FAIL")

#4 OR Logic

student_id = input("Do you have a school ID? (y/n): ").lower()
guest_pass = input("Do you have a guest pass? (y/n): ").lower()

if student_id == "y" or guest_pass == "y":
    print("Access granted. Welcome inside!")
else:
    print("Sorry, you cannot enter without proper access.")

#5 NOT Logic

blocked = input("Is your account blocked? (y/n): ").lower()

if not (blocked == "y"):
    print("Login successful. You can continue.")
else:
    print("Login failed. Your account is blocked.")

#6 Combining AND/OR with Precedence

experience = int(input("Enter your years of work experience: "))
degree = input("Do you have a college degree? (y/n): ").lower()
certification = input("Do you have a professional certification? (y/n): ").lower()

if experience >= 2 and (degree == "y" or certification == "y"):
    print("You qualify for the job position.")
else:
    print("You do not meet the job requirements.")