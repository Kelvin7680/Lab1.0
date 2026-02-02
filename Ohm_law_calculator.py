while True:
    try:
        voltage = float(input("Enter the voltage (V): "))
        resistance = float(input("Enter the resistance (Ohms): "))
        if resistance == 0:
            print("Error:Resistance cannot be zero.")
            continue
        current = voltage / resistance
        power = voltage*current
        print(f"Current(A){current}")
        print(f"Power(W){power}")
    except ValueError:
        print("Error:Please enter numeric values only")  
        continue
    again = input("Do you want to perform another calculation?(yes/no):").strip().lower()  
    if again !='yes': 
        print("Goodbye") 
        break