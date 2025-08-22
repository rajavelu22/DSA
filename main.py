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
# Input = list(map(int, input().split()))
# print(OptimalSolution(Input))

################################################################################

def SecondLargestNumber(numbers):
    first = second = float('-inf')
    for number in numbers:
        if number > first:
            second = first
            first = number
        elif number > second and number != first:
            second = number
    return second
# Input = list(map(int, input().split()))
# print(SecondLargestNumber(Input))

################################################################################

def CheckIfSorted(Input):
    for i in range(len(Input)-2):
        if Input[i] > Input[i+1]:
            return False
    return True
    
Input = list(map(int, input().split()))
print(CheckIfSorted(Input))

################################################################################