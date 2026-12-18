#Q18. Write a function that takes a string and returns the count of vowels in the string.

def vowels(text):
    vowel=['A','E','I','O','U','a','e','i','o','u']
    count=0
    for c in text:
        if c in vowel:
            count=count+1
    return count
w=str(input("Enter the string : "))
print(vowels(w))
