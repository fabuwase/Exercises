# Number=float(input("Enter a number"))
# if Number < 0:
#     print ("This number is negative!")
# elif Number > 0:
#     print ("This number is positive")
# elif Number ==0:
#     print ("This is equal to zero")

# Age=int(input("Enter your age"))
# if Age < 13:
#     print ("Child")
# elif 13 <= Age <= 19:
#     print ("Teeneger")
# elif Age > 19:
#     print ("Adult")


# day_name=input("enter day numnber")
# match day_name:
#     case "1":
#         print("Monday")
#     case "2":
#         print("Tuesday")
#     case "3":
#         print("Wednesday")
#     case "4":
#         print("Thursaday")
#     case "5":
#         print("Friday")
#     case "6":
#         print("Saturday")
#     case "7":
#         print("Sunday")
#     case _:
#         print("Invalid")


# def square(num):
#     num = float(input("Enter a number:"))
#     import math
#     print(math.sqrt(num))
# square("num")


def check_even(num):
    num = int(input("Enter number"))
    if num % 2 == 0:
        print("This number is Even")
    else:
        print("This number is Odd")
check_even("num")

