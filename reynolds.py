rho = float(input("density (kg/m^3): "))
velocity = float(input("velocity (m/s): "))
diameter = float(input("pipe diameter (m): "))
viscosity = float(input("viscosity (pa*s): "))

re = (rho* velocity * diameter) / viscosity
print("Reynolds number is:", re)
if re < 2300:
    print("Flow is Laminar")
else:
    print("Flow is Turbulent or Transitional")    