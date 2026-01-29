# This is a simple calculator function
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

if __name__ == "__main__":
    result_add = add_numbers(5, 3)
    result_sub = subtract_numbers(10, 4)
    print(f"The sum is: {result_add}")
    print(f"The difference is: {result_sub}")