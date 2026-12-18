#Q15. Write a function that takes a number and returns whether it is a palindrome.

def palindrome():
    str=input("Enter number : ")
    if str==str[::1]:
       return "It is palindrome."
    else:
       return "It is not palindrome."
print(palindrome())