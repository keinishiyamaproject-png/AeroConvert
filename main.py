function = input("WHat do you want to calculate? (knots-to-mph, feet-to-meters, celsius-to-fahrenheit, psi-to-pascals):")


value = float(input("Enter the value you want to convert:")) 


if function == "knots-to-mph":
    answer= value*1.15078
    print(f"{value} knots = {answer} mph")
elif function == "feet-to-meters":
    answer = value*0.3048
    print(f"{value} feet = {answer} meters")
elif function == "celsius-to-fahrenheit":
    answer = (value*1.8)+32 
    print(f"{value} degrees Celsius = {answer} degrees Fahrenheit")
elif function == "psi-to-pascals":
    answer = value*6894.76
    print(f"{value} psi = {answer} pascals")
else:
    print("Invalid function selected. Please choose from the provided options.")




