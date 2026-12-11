def calculate(n):
    # Числа Фибоначчи (main)
    if n <= 1:
        return n
    return calculate(n - 1) + calculate(n - 2)

print("Фибоначчи:", calculate(5))
