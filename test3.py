

def factorial(num):
    result = 1
    for i in range(1, num+1):
        result *= i
    return result


def sum_of_digits():
    s = str(factorial(100))
    sum = 0
    for char in s:
        sum += int(char)
    return sum


if __name__ == '__main__':
    print(factorial(100))
    print(sum_of_digits())