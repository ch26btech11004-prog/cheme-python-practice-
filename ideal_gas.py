R = .0821

print("Ideal Gas Law Solver: PV = nRT")
print("which variable do you wangt to solve for?")
choice = input("Type P , V, n, or T: ")

if choice == "p":
    v = float(input("Enter Volume (V) in liters: "))
    n = float(input("Enter Moles (n): "))
    T = float(input("Enter Temperature (T) in kelvin: "))

    P =(n*R*T) / V
    print("pressure (p) =",P,"atm")

elif choice =="V":    
    P =float(input("Enter Pressure (P) in atm: "))
    n = float(input("Enter Moles (n): "))
    T = float(input("Enter Temperature (T) in kelvin: "))

    V =(n*R*T) / P
    print("Volume (V) =",V, "Liters")

elif choice == "n":
    P =float(input("Enter Pressure (P) in atm: "))
    V = float(input("Enter Volume (V) in liters: "))
    T = float(input("Enter Temperature (T) in kelvin: "))

    n =(P * V) / (R * T)
    print("Moles (n)=",n,"mol")

elif choice == "T":
    P =float(input("Enter Pressure (P) in atm: "))
    v = float(input("Enter Volume (V) in liters: "))    
    n = float(input("Enter Moles (n): "))

    T =(P * V) / (R * n)
    print("Temperature (T)",T,"kelvin")

else:
    print("Invalid choice! Please run the program again and type P, V,n, or T.")    