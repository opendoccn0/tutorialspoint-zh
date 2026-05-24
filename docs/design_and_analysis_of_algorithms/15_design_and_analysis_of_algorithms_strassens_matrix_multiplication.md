# Strassen’s Matrix Multiplication

* * *

Strassen’s Matrix Multiplication is the divide and conquer approach to solve the matrix multiplication problems. The usual matrix multiplication method multiplies each row with each column to achieve the product matrix. The time complexity taken by this approach is **O(n³)**, since it takes two loops to multiply. Strassen’s method was introduced to reduce the time complexity from **O(n³)** to **O(n^(log 7))**.

## Naïve Method

First, we will discuss naïve method and its complexity. Here, we are calculating Z=