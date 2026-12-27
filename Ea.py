import math

A = float(input("Enter pre-exponential factor A(1/s): "))
Ea = float(input("Enter activation energy Ea(J/mol): "))
T = float(input("enter temperature t (k): "))
R = 8.314

k = A*math.exp(-Ea/(R*T))
print("Rate constant k(1/s):",round(k,4))