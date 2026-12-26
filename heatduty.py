mass_flow = 2.5 #kg/s
cp_water = 4.184 #kJ/(kg.K)
t_in = 25.0
t_out = 85.0

if t_in < 0 or t_out >100:
    print("waring :temperature is outside liqiud water range at 1 atm!")
else:
    heat_duty = mass_flow* cp_water*(t_out - t_in)
    print(f"Reqired heat duty : {heat_duty:.2f} kw")