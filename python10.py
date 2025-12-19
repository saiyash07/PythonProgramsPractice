n= int(input("Enter a number:"))
if n>0:
    print("positive")
if n==0:
    print("zero")
if n<0:
    print("negative")

age=int(input("enter your age"))
if age>20:
    print("Adult")
if 13<= age<=20:
    print("teenager")
if age<13:
    print("child")
def greet():
    print("hello")
greet()
def square(n):
    return n*n
print(square(5))