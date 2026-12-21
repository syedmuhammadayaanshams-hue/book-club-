num = int(input("Enter a number: "))
temp = num
total = 0
digits = len(str(num))

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    digits -= 1
    temp //= 10

if total == num:
    print(num, "is a Disarium number")
else:
    print(num, "is not a Disarium number")