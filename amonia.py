N2moles = float(input("Enter N2moles: " ))
H2moles = float(input("Enter H2moles: " ))

batches = min(N2moles/1,H2moles/3)
NH3moles =batches*2

print(f"Ammonia produced: {NH3moles:.1f} moles")