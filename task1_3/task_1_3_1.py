def fizzbuzz(n: int) -> list:
    """Возвращает список строк по правилам FizzBuzz от 1 до n."""
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

if __name__ == "__main__":
    try:
        n = int(input("Введите число n: "))
        for item in fizzbuzz(n):
            print(item)
    except ValueError:
        print("Ошибка: введите целое число.")