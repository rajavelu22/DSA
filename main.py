#22-08-2025
#To find the largest number in a list
def find_largest_number(numbers):
    numbers.sort()
    return numbers[-1]

def OptimalSolution(Input):
    largest = Input[0]
    for number in Input:
        if number > largest:
            largest = number
    return largest
Input = list(map(int, input().split()))
print(OptimalSolution(Input))