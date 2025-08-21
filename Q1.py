# Correct PIN
pin = 5432

# Take input from user
user_input = int(input("Enter 4-digit PIN: "))

# Extract digits of correct PIN
p4 = pin % 10        # last digit
p3 = (pin // 10) % 10
p2 = (pin // 100) % 10
p1 = (pin // 1000) % 10

# Extract digits of user entered number
u4 = user_input % 10
u3 = (user_input // 10) % 10
u2 = (user_input // 100) % 10
u1 = (user_input // 1000) % 10

# Condition checks
if (p1 == u1 and p2 == u2 and p3 == u3 and p4 == u4):
    print("Access Granted")
elif (p1 == u1 and p2 == u2):
    print("Partially Correct: You are close")
else:
    print("Access Denied")
