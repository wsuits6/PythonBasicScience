def kinetic_energy(mass, velocity=1.0):
    return 0.5 * mass * velocity ** 2

print(kinetic_energy(2, 3))   # uses velocity=3
print(kinetic_energy(2))      # uses default velocity=1
