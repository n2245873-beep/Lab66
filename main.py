
from decorator import square_result


@square_result
def calculate(number):
    return number + 5


result = calculate(3)

print("Результат:", result)
