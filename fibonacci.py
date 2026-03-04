def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]
        
        value = fibonacci(n - 1) + fibonacci(n - 2)

        cache[n] = value
        
        return value

    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()
    print(f"fib(10) = {fib(10)}")
    print(f"fib(15) = {fib(15)}")
