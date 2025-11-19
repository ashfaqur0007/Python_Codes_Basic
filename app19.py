try:
    age =int(input(">age:"))
    print(age)
    income=20000/age
except ValueError:
    print("you can not give other characters only number allowed")
except ZeroDivisionError:
    print("you cant divide by zero")