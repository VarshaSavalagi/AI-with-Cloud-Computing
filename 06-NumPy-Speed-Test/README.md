# NumPy Speed Test

## Assignment Details

**Assignment Name:** NumPy Speed Test

## Objective

To compare the execution performance of Python Lists and NumPy Arrays using one million numbers and analyze the efficiency of NumPy for numerical computations.

## Problem Statement

Create a Python program that:

* Generates 1 million numbers
* Performs multiplication operations using Python Lists
* Performs multiplication operations using NumPy Arrays
* Measures execution time for both approaches
* Compares performance
* Records observations

## Technologies Used

* Python 3
* NumPy
* Time Module

## Methodology

1. Create a Python List containing 1 million numbers.
2. Measure the time required to multiply each element by 2.
3. Create a NumPy Array containing 1 million numbers.
4. Measure the time required to multiply each element by 2.
5. Compare the execution times.
6. Calculate the performance improvement.

## Sample Output

```text
Creating 1 Million Numbers...

Performance Results
------------------------------

Python List Time : 0.089231 seconds
NumPy Array Time : 0.005872 seconds

NumPy is approximately 15.20x faster.

Observations:
1. NumPy performs operations significantly faster than Python lists.
2. NumPy uses optimized C-based implementations internally.
3. NumPy is ideal for large-scale numerical and AI computations.
```

## Observations

1. NumPy arrays execute operations significantly faster than Python lists.
2. NumPy uses vectorized computations that reduce processing time.
3. NumPy is highly efficient for Machine Learning, Data Science, and Artificial Intelligence applications.

## Program Output

![alt text](<Screenshot 2026-06-03 135936.png>)

## Learning Outcome

Through this assignment, I learned:

* The importance of performance optimization
* The advantages of NumPy over traditional Python lists
* How vectorized operations improve execution speed
* Why NumPy is widely used in AI and Data Science

## Conclusion

This assignment demonstrates that NumPy provides superior performance for large-scale numerical computations. Its optimized architecture makes it an essential library for Artificial Intelligence, Machine Learning, and scientific computing applications.
