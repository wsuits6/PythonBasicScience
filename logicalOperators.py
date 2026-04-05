age = 22
has_id = True

# and — both must be True
if age >= 18 and has_id:
    print("You can enter")

# or — at least one must be True
is_student = False
is_staff = True

if is_student or is_staff:
    print("Access granted")

# not — flips True to False and vice versa
logged_in = False

if not logged_in:
    print("Please log in")
