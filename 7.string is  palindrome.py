#7.Check if a string is palindrome
str = input("Enter a string name::")
if str == str[::-1]:
    print("it is a palindrome")
else:
    print("it is not a palindrome")