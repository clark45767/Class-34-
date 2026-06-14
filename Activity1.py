#Reverse Lab
#Topics: Digit Extraction | Reverse Number |Power of 4

print("=== Reverse Lab===")
print()

# Part 1 - Digit Scanner
n = int(input("Enter a number"))
temp = n
while temp > 0:
    print(" last digit:", temp % 10, " remaining:", temp // 10)
    temp = temp // 10
print()

# Part 2 - Number Flipper
def flipNumber(num): 
    if num // 10 == 0:
        return num
    last = num % 10
    rest = flipNumber(num // 10)
    return last * pow(10, len(str(rest))) + rest
n2 = int(input("Flip a number: "))
print(n2, "flipped ->", flipNumber(n2))
print()

#Part 3 - Name Flipper
def flipName(s):
    if len(s) == 1:
        return s
    return flipName(s[1:]) + s[0]

name = input("Enter your name : ")
print(name, "->", flipName(name))
print()

#Part 4 - Power of 4?
def isPower4(n):
    if n <= 0:
        return False     #Stop - Impossible
    if n == 1:
        return True      #stop - confirmed!
    if n % 4 == 0:
        return isPower4(n // 4)
    return False
print("16 ->", isPower4(16), "  12 ->", isPower4(12))

guess = int(input("Test your own number:"))

guess = int(input("Test your own number: "))
print(guess, "-> of 4?" , isPower4(guess))