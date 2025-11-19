name=input("Enter your name: ")
name_length=len(name)
if name_length < 3:
    print("Name must be greater than 3 characters long")
elif name_length > 50:
    print("Name must be less than 50 characters long")
else:
    print(f'name is good .So,you are {name}')
