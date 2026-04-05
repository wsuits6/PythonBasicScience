error = 100.0
tolerance = 0.01
iteration = 0

while error > tolerance:
    error = error * 0.5  # pretend this is some solver shrinking error
    iteration += 1
    print(f"Iteration {iteration}, error = {error:.4f}")

print("Converged!")

