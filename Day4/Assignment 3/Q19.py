#Q19. Write a function that takes a string and returns whether it is a palindrome.

def palindrome_string():
    str=input("Enter string : ")
    if str==str[::-1]:
       return "It is palindrome."
    else:
       return "It is not palindrome."
print(palindrome_string())