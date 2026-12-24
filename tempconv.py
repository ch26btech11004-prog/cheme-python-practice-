#basic chemical engineering unit converter
#converts temperature (C->K,F) and pressure(bar -> kpa,psi)

print("----chem basic unit converter ---")

#inputs
temp_c = float(input("Enter temperature in Celcius: "))
p_bar = float(input("Enter pressure in bar: "))

#temp conversion
temp_K = temp_c + 273.15
temp_f = (temp_c * 9/5)+32

#pressure conversion
p_kpa = p_bar * 100
p_psi = p_bar * 14.5038

#output
print("\n ---results---")
print(f"Temperature:{temp_K:.2f} K | {temp_f :.2f} F")
print(f"pressure:  {p_kpa: .2f} kpa | {p_psi:.2f} psi ")