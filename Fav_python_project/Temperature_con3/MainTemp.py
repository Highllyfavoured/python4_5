import Temp_def

while True:
    print("\nTemperature Converter")
    print("Mathematical Conversion Options")
    print("Select from the option below")
    print("1. Celsius to Fahrenheit:")
    print("2. Fahrenheit to Celsius: ")
    print("3. Celsius to Kelvin: ")
    print("4. Kelvin to Celsius: ")
    print("5. Fahrenheit to Kelvin: ")
    print("6. Kelvin to Fahrenheit: ")
    print("0. Exist")

    try:
        choice = int(input("Please enter your choice number from0-6"))
        if choice == 1 or choice == 3:
            Temp1 = float(input("Please enter your temperature in celsius"))
        elif choice == 2 or choice == 5:
            Temp2 = float(input("Please enter your temperature in fahrenheit"))
        elif choice == 4 or choice == 6:
            Temp3 = float(input("Please enter your temperature in kelvin"))
        else:
            print("Invalid input")
            pass
       
    except ValueError as e:
        print("Invalid input:", e)   
        continue
    if choice == 0:     
     print("Thank you, you have come to the end of this temperature converter")
     break
    elif choice == 1:
        (c*9/5) + 32
