from algo import factorial, fibonacci

def test_math():
    assert factorial(5) == 120
    assert fibonacci(5) == 5
    print("Все тесты пройдены успешно!")

if __name__ == "__main__":
    test_math()
