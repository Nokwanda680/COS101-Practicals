# NAME: NOKWANDA
# SURNAME: NKOSANA
# STUDENT NUMBER: 4564616

# PRACTICAL 3

# Exercise 1

name=(input("Enter your name:"))
surname=(input("Enter your surname:"))
age=int(input("Enter your age:"))
studentage= age+5
print("Hello", name, surname, "You are currently", age,"In 5 years you will be",studentage)

# Exercise 2
A=float(input("Enter price of item 1:"))
B=float(input("Enter price of item 2:"))
C=float(input("Enter price of item 3:"))
D=float(input("Enter price of item 4:"))
E=float(input("Enter price of item 5:"))
total=A+B+C+D+E
Discount=total * 0.1
New_amount=total-Discount
print("The amount need to be paid after 10% discount is:",New_amount)



