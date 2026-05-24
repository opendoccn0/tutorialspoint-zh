# 数据结构与算法斐波那契数列

* * *

斐波那契数列通过添加两个先前的数字来生成后续的数字。斐波那契数列从两个数字开始 - **F [0]和 F [1]**。[F 0]和F [1]的初始值可以分别取0、1或1、1。

斐波那契数列满足以下条件 -

```
Fn = Fn-1 + Fn-2

```

因此，斐波那契数列可以如下所示 -

F [8] = 0 1 1 2 3 5 8 13

或者，这个 -

F [8] = 1 1 2 3 5 8 13 21

出于说明目的，F [8]的斐波那契显示为 -

![斐波那契动画](img/4af95dc3587ff740d8c573dcda4e8b0b.png)

## 斐波那契迭代算法

首先，我们尝试起草斐波那契数列的迭代算法。

```
Procedure Fibonacci(n)
   declare f0, f1, fib, loop 

   set f0 to 0
   set f1 to 1

   <b>display f0, f1</b>

   for loop ← 1 to n

      fib ← f0 + f1   
      f0 ← f1
      f1 ← fib

      <b>display fib</b>
   end for

end procedure

```

## 斐波那契递归算法

让我们学习如何创建斐波那契数列的递归算法。递归的基本标准。

```
START
Procedure Fibonacci(n)
   declare f0, f1, fib, loop 

   set f0 to 0
   set f1 to 1

   display f[0], f[1]

   for loop ← 1 to n

      fib ← f0 + f1   
      f0 ← f1
      f1 ← fib

      display fib
   end for

END

```

### 例子

[C](javascript:void(0);) [C++](javascript:void(0);) [Java](javascript:void(0);) [Python](javascript:void(0);)

```
#include <stdio.h>
int factorial(int n) {
   //base case
   if(n == 0) {
      return 1;
   } else {
      return n * factorial(n-1);
   }
}
int fibbonacci(int n) {
   if(n == 0){
      return 0;
   } else if(n == 1) {
      return 1;
   } else {
      return (fibbonacci(n-1) + fibbonacci(n-2));
   }
}
int main() {
   int n = 5;
   int i;

   printf("Factorial of %d: %d\n" , n , factorial(n));
   printf("Fibbonacci of %d: " , n);
   for(i = 0;i<n;i++) {
      printf("%d ",fibbonacci(i));            
   }
}

```

### 输出

```
Factorial of 5: 120
Fibbonacci of 5: 0 1 1 2 3 

```

```
// C++ Code for Fibonacci series
#include <iostream>
int factorial(int n) {
   //base case
   if(n == 0) {
      return 1;
   } else {
      return n * factorial(n-1);
   }
}
int fibbonacci(int n) {
   if(n == 0){
      return 0;
   } else if(n == 1) {
      return 1;
   } else {
      return (fibbonacci(n-1) + fibbonacci(n-2));
   }
}
int main() {
   int n = 5;
   int i;
   std::cout << "Factorial of " << n << ": " << factorial(n) << std::endl;
   std::cout << "Fibbonacci of " << n << ": ";
   for(i = 0;i<n;i++) {
      std::cout << fibbonacci(i) << " ";            
   }
}

```

### 输出

```
Factorial of 5: 120
Fibbonacci of 5: 0 1 1 2 3 

```

```
// Java Code for Fibonacci series
public class Fibonacci {
    public static int factorial(int n) {
        // base case
        if (n == 0) {
            return 1;
        } else {
            return n * factorial(n - 1);
        }
    }
    public static int fibonacci(int n) {
        if (n == 0) {
            return 0;
        } else if (n == 1) {
            return 1;
        } else {
            return fibonacci(n - 1) + fibonacci(n - 2);
        }
    }
    public static void main(String[] args) {
        int n = 5;
        int i;
        System.out.println("Factorial of " + n + ": " + factorial(n));
        System.out.print("Fibonacci of " + n + ": ");

        for (i = 0; i < n; i++) {
            System.out.print(fibonacci(i) + " ");
        }
    }

```

### 输出

```
Factorial of 5: 120
Fibonacci of 5: 0 1 1 2 3 

```

```
#Python code for fibonacci Series
def factorial(n):
   # base case
   if n == 0:
      return 1
   else:
      return n * factorial(n-1)

def fibonacci(n):
   if n == 0:
      return 0
   elif n == 1:
      return 1
   else:
      return fibonacci(n-1) + fibonacci(n-2)

if __name__ == "__main__":
   n = 5
   print("Factorial of", n, ":", factorial(n))
   print("Fibonacci of", n, ": ")
   for i in range(n):
      print(fibonacci(i))

```

### 输出

```
Factorial of 5 : 120
Fibonacci of 5 : 
0
1
1
2
3

```