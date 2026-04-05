# break — stop when you find what you need
for i in range(10):
    if i == 5:
        print("Found 5, stopping")
        break
    print(i)

# continue — skip odd numbers
for i in range(10):
    if i % 2 != 0:
        continue        # skip odd
    print(i)            # only prints 0, 2, 4, 6, 8
