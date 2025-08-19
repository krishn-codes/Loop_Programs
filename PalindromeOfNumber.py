num = int(input("Enter the number:"))
a = num
rev = 0
while num > 0:
    d = num % 10
    rev = rev * 10 + d
    num //= 10
if a == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")        