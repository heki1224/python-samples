import time
from functools import wraps

def measure_time(func):
    """関数の実行時間を計測するデコレータ"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        print(f"'{func.__name__}' took {execution_time:.4f} seconds to execute.")
        return result
    return wrapper

@measure_time
def complex_calculation(n: int):
    """時間がかかる処理のシミュレーション"""
    total = sum(i**2 for i in range(n))
    time.sleep(0.1)
    return total

if __name__ == '__main__':
    print("Starting calculation...")
    complex_calculation(100000)
    print("Calculation finished.")