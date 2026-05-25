# AWK - 循环

* * *

本章通过适当的示例解释了 AWK 的循环。循环用于以重复的方式执行一组操作。只要循环条件为真，循环就会继续执行。

## For循环

**for**循环的语法是 -

### 句法

```
for (initialization; condition; increment/decrement)
   action

```

最初，**for**语句执行初始化操作，然后检查条件。如果条件为真，则执行操作，然后执行递增或递减操作。只要条件为真，循环就会继续执行。例如，以下示例使用**for**循环打印 1 到 5 -

### 例子

```
[jerry]$ awk 'BEGIN { for (i = 1; i <= 5; ++i) print i }'

```

执行此代码时，您将得到以下结果 -

### 输出

```
1
2
3
4
5

```

## While 循环

while循环不断执行操作，直到特定的逻辑条件计算为 true **。****这是while**循环的语法-

### 句法

```
while (condition)
   action

```

AWK首先检查条件；如果条件为真，则执行该操作。只要循环条件计算结果为 true，就会重复此过程。例如，以下示例使用**while**循环打印 1 到 5 -

### 例子

```
[jerry]$ awk 'BEGIN {i = 1; while (i < 6) { print i; ++i } }'

```

执行此代码时，您将得到以下结果 -

### 输出

```
1
2
3
4
5

```

## Do-While 循环

do **-while**循环与 while 循环类似，不同之处在于测试条件是在循环末尾评估的。**这是do-while**循环的语法-

### 句法

```
do
   action
while (condition)

```

在**do-while**循环中，即使条件语句的计算结果为 false，操作语句也至少执行一次。例如，以下示例使用**do-while**循环打印 1 到 5 个数字 -

### 例子

```
[jerry]$ awk 'BEGIN {i = 1; do { print i; ++i } while (i < 6) }'

```

执行此代码时，您将得到以下结果 -

### 输出

```
1
2
3
4
5

```

## 中断声明

顾名思义，它用于结束循环执行。下面是一个当总和大于 50 时结束循环的示例。

### 例子

```
[jerry]$ awk 'BEGIN {
   sum = 0; for (i = 0; i < 20; ++i) { 
      sum += i; if (sum > 50) break; else print "Sum =", sum 
   } 
}'

```

执行此代码时，您将得到以下结果 -

### 输出

```
Sum = 0
Sum = 1
Sum = 3
Sum = 6
Sum = 10
Sum = 15
Sum = 21
Sum = 28
Sum = 36
Sum = 45

```

## 继续声明

**continue**语句在循环内使用以跳到循环的下一次迭代。当您希望跳过循环内某些数据的处理时，它非常有用。例如，以下示例使用**continue**语句打印 1 到 20 之间的偶数。

### 例子

```
[jerry]$ awk 'BEGIN {
   for (i = 1; i <= 20; ++i) {
      if (i % 2 == 0) print i ; else continue
   } 
}'

```

执行此代码时，您将得到以下结果 -

### 输出

```
2
4
6
8
10
12
14
16
18
20

```

## 退出声明

它用于停止脚本的执行。它接受一个整数作为参数，它是 AWK 进程的退出状态代码。如果未提供参数，**退出**将返回状态零。下面是当总和大于 50 时停止执行的示例。

### 例子

```
[jerry]$ awk 'BEGIN {
   sum = 0; for (i = 0; i < 20; ++i) {
      sum += i; if (sum > 50) exit(10); else print "Sum =", sum 
   } 
}'

```

### 输出

执行此代码时，您将得到以下结果 -

```
Sum = 0
Sum = 1
Sum = 3
Sum = 6
Sum = 10
Sum = 15
Sum = 21
Sum = 28
Sum = 36
Sum = 45

```

让我们检查脚本的返回状态。

### 例子

```
[jerry]$ echo $?

```

执行此代码时，您将得到以下结果 -

### 输出

```
10

```