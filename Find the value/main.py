d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

print("Welcome to the Dictionary Program")
print("The dictionary contains:")
print(d)

key = int(input("Enter a key: "))

if key in d:
    print("Key found!")
    print("The value is:")
    print(d[key])
else:
    print("Key not found.")

print("Thank you for using the program.")
print("Program ended.")
print("Have a nice day!")