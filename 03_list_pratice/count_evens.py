# Write a function that takes a list of numbers and returns how many of them are even number

def count_evens(numbers):

    count = 0

    for num in numbers:
        if num % 2 == 0:
           count += 1

    return count

print(count_evens([1, 2, 4, 7 , 8]))