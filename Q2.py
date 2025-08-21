# Take input
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))

# Check validity
if (a + b > c) and (b + c > a) and (a + c > b):
    print("Valid Triangle")

    # Check type of triangle
    if a == b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")

    # Check for Right Angled Triangle
    sides = [a, b, c]
    sides.sort()   # smallest → largest
    if sides[2]**2 == sides[0]**2 + sides[1]**2:
        print("Right Angled Triangle")
else:
    print("Not a Triangle")
