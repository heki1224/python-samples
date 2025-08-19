def add(a: int, b: int) -> int:
    """2つの整数を加算して返す"""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
    return a + b

if __name__ == '__main__':
    result = add(10, 5)
    print(f"10 + 5 = {result}")