#Maths guide on how to use (a + b)^2

print("Welcome to the first part of identities \n")
print("Today's identity is (a + b)^2 ")

print()

print("Choose any two-digit number to be squared")

print()

num = int(input("Number: "))

if num<10 or num>99:
	print("Choose a 2 digit number")
else:
	print("Represent that number as the sum of two numbers a and b. Try it yourself")

a = int(input("a: "))
b = int(input("b: "))

if a + b != num:
    print("These two numbers don't add up to the given number")
    print(f"But don't worry I have changed {b} to {num - a}")
    b = num - a
print()

print("Good, now lets use our formula:")
print("(a + b)^2 = a^2 + 2ab + b^2")

print()

print(f"({a} + {b})^2 = {a}^2 + 2*{a}*{b} + {b}^2 ")
print(f"{a*a} + {2*a*b} + {b*b}")
print()
sum = a*a + 2*a*b + b*b

print("Try to do the sum yourself!")
sum_their = int(input("Sum: "))

print()

if sum_their == sum:
	print("Nice! You just learnt the first identity")
else:
	print(f"Gotta practice your addition first, its {sum}")
