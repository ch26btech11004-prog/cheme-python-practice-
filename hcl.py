Cl2moles = float(input("Enter Cl2moles: " ))
H2moles = float(input("Enter H2moles: " ))

batches = min(Cl2moles/2,H2moles/2)
HCLmoles =batches*2

print(f"Ammonia produced: {HCLmoles:.1f} moles")