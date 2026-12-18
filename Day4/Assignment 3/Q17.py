#Q17. Write a function that takes a list and returns the largest element without using max().

def find_largest(numbers):
    # Return None if the list is empty to avoid errors
    if not numbers:
        return None
    
    # Start by assuming the first element is the largest
    largest = numbers[0]
    
    # Loop through the list and compare each number
    for num in numbers:
        if num > largest:
            largest = num
            
    return largest

# Example usage:
my_list = [12, 45, 7, 89, 23]
print(find_largest(my_list))  # Output: 89