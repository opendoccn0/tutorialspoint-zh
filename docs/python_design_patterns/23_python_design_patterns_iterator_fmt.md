# Python 设计模式 - 迭代器

* * *

迭代器设计模式属于`Behave`设计模式类别。开发人员几乎在每种编程语言中都会遇到迭代器模式。该模式的使用方式有助于以顺序方式访问集合（类）的元素，而无需了解底层设计。

## 如何实现迭代器模式？

现在我们将了解如何实现迭代器模式。

```
import time

def fib():
   a, b = 0, 1
   while True:
      yield b
      a, b = b, a + b

g = fib()

try:
   for e in g:
      print(e)
      time.sleep(1)

except KeyboardInterrupt:
   print("Calculation stopped")

```

### 输出

上述程序生成以下输出 -

![迭代器](img/2d1b763e16eb6a4d5611790f3ba43bc5.png)

如果你关注模式，斐波那契数列就印有迭代器模式。强制终止用户时，将打印以下输出 -

![斐波那契数列](img/0b834a7465b79522c20f647cfc4d2ce0.png)

### 解释

此 Python 代码遵循迭代器模式。这里，增量运算符用于开始计数。计数在用户强制终止时结束。