import calc_def

print("Calculation Operation")
print("Select operation")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Square root")
print("6. Exponential")
print("0. Exit")

while True:
    try:    
        choice = input("enter choice 0-6")

        if choice == '0':
            break 
        elif choice == '1' or choice == '2' or choice == '3' or choice == '4' or choice == '6':
            a = float(input("Enter figure: "))
            b = float(input("Enter a second figure: "))
        elif choice == '5':
            c = float(input("enter a number"))
        else:
            pass
    except ValueError as e:
        print("invalid input")
        continue
    if choice == '1':
        print(f"sum of a and b is {calc_def.add(a, b)}")
    elif choice == '2':
        print(f"Difference between a and b is{calc_def.subtract(a, b)}")
    elif choice == '3':
        print(f"Multiplication of a and b is: {calc_def.multiply(a, b)}")
    elif choice == '4':
        print(f"Divison of a by b gives: {calc_def.divide(a, b)}")
    elif choice == '5':
        print(f"the square root of c is {calc_def.sqrt(c)}")
    elif choice == '6':
        print(f"Exponential function of a and b is: {calc_def.exp(a, b)}")
    else:
        print("Invalid input try again")
