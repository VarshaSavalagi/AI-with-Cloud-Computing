import time
import numpy as np

SIZE = 1_000_000

print("Creating 1 Million Numbers...\n")

# Python List Test
python_list = list(range(SIZE))

start_time = time.time()

python_result = [x * 2 for x in python_list]

python_time = time.time() - start_time

# NumPy Array Test
numpy_array = np.arange(SIZE)

start_time = time.time()

numpy_result = numpy_array * 2

numpy_time = time.time() - start_time

print("Performance Results")
print("-" * 30)

print(f"Python List Time : {python_time:.6f} seconds")
print(f"NumPy Array Time : {numpy_time:.6f} seconds")

speedup = python_time / numpy_time

print(f"\nNumPy is approximately {speedup:.2f}x faster.")

print("\nObservations:")
print("1. NumPy performs operations significantly faster than Python lists.")
print("2. NumPy uses optimized C-based implementations internally.")
print("3. NumPy is ideal for large-scale numerical and AI computations.")