# 等价划分测试

* * *

## 什么是等价划分测试？

等价划分也称为等价类划分。它缩写为ECP。它是一种软件测试技术，它将被测应用程序的输入测试数据划分为每个分区，至少一次可以从中导出测试用例的等效数据。

这种方法的优点是，由于测试用例数量较少，因此可以减少执行软件测试所需的时间。

## 例子：

下面的示例最好地描述了等价类分区：

```
Assume that the application accepts an integer in the range 100 to 999
Valid Equivalence Class partition: 100 to 999 inclusive.
Non-valid Equivalence Class partitions: less than 100, more than 999, decimal numbers and alphabets/non-numeric characters.

```