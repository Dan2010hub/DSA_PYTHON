# Find the biggest numner in a list without using Python's built in max() function


def find_max(numbers):

    biggest = numbers[0]

    for num in numbers:
        if num > biggest:
            biggest = num
    return biggest

print(find_max([3,1,9,4,2]))
print(find_max([10, 5, 8]))
print(find_max([-5, -2, -10]))