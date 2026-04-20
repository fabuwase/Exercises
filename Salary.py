def calculate_salary ():
    salary= int(input("Enter your current salary: "))
    experience= int(input("Enter years of experience: "))
    if experience >= 10:
        print("Your salary is: " , salary + (salary * 0.5))
    elif experience >= 5:
        print("Your salary is: " , salary + (salary * 0.2))
    else:
        print("No increase")
calculate_salary()