weight=input("Enter your weight: ")
ask=input("Weight in L(lb) or K(kg): ")
if ask=="l" or ask=="L" :
    weight_lb=float(weight)*2.22
    print("Your weight in pound is : ",weight_lb)
else:
    weight_kg=float(weight)*0.45
    print("Your weight in kg is : ",weight_kg)
