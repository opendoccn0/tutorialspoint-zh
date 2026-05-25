# 计算机编程 - 变量

变量是您为计算机内存位置指定的名称，用于在计算机程序中存储值。

例如，假设您想要在程序中存储两个值 10 和 20，并且在稍后阶段，您想要使用这两个值。让我们看看你会怎么做。以下是以下三个简单步骤 -

*   创建具有适当名称的变量。
*   将您的值存储在这两个变量中。
*   检索并使用变量中存储的值。

## 创建变量

创建变量在 C 编程中也称为`声明变量`。不同的编程语言有不同的在程序中创建变量的方法。例如，C 编程有以下创建变量的简单方法 -

```c
#include <stdio.h>

int main() {
   int a;
   int b;
}
```

上面的程序创建两个变量来保留两个名为`a`和`b`的内存位置。我们使用`int`关键字创建这些变量来指定变量`数据类型`，这意味着我们希望在这两个变量中存储整数值。同样，您可以创建变量来存储`long`、`float`、`char`或任何其他数据类型。例如 -

```c
/* variable to store long value */
long a;

/* variable to store float value */
float b;
```

您可以通过将类似类型的变量放在一行中但用逗号分隔来创建它们，如下所示 -

```c
#include <stdio.h>

int main() {
   int a, b;
}
```

下面列出了您需要牢记的有关变量的要点 -

*   变量名可以保存单一类型的值。例如，如果变量`a`已定义为`int`类型，则它只能存储整数。
*   C 编程语言需要创建变量，即在程序中使用变量之前进行声明。尽管Python等编程语言允许您在不创建变量的情况下使用变量名称，但您无法在程序中使用变量名称而不创建它。
*   变量名只能在程序中使用一次。例如，如果已定义变量`a`来存储整数值，则不能再次定义`a`来存储任何其他类型的值。
*   有些编程语言，如 Python、PHP、Perl 等，不希望您在创建变量时指定数据类型。因此，您可以存储整数、浮点数或长整型，而无需指定其数据类型。
*   您可以为变量指定任何名称，例如`age`、`sex`、`salary`、`year1990`或您想要指定的任何其他名称，但大多数编程语言只允许在变量名称中使用有限的字符。目前，我们建议在变量名称中仅使用`a....z、A....Z、0....9`，并仅使用字母而不是数字来开始其名称。
*   几乎所有编程语言都不允许以数字开头变量名称，因此`1990year`不是有效的变量名称，而`year1990`或`ye1990ar`是有效的变量名称。

每种编程语言都提供了更多与变量相关的规则，当您进一步详细了解该编程语言时，您将了解它们。

## 将值存储在变量中

您已经在上一节中看到了我们如何创建变量。现在，让我们在这些变量中存储一些值 -

```c
#include <stdio.h>

int main() {
   int a;
   int b;

   a = 10;
   b = 20;
}
```

上面的程序有两个附加语句，其中我们将 10 存储在变量`a`中，将 20 存储在变量`b`中。几乎所有编程语言都有类似的在变量中存储值的方法，其中我们将变量名称保留在等号 `=` 的左侧，无论我们想要在变量中存储什么值，我们都将该值保留在右侧。

现在，我们已经完成了两个步骤，首先我们创建了两个变量，然后我们在这些变量中存储了所需的值。现在变量`a`的值为 10，变量`b`的值为 20。换句话说，当执行上述程序时，名为`a`的内存位置将保存 10，而名为`b`的内存位置将保存 20。

## 访问变量中存储的值

如果我们不使用变量中存储的值，那么创建变量并在其中存储值就没有意义。我们知道上面的程序有两个变量`a`和`b`，它们分别存储值10和20。因此，让我们尝试打印存储在这两个变量中的值。以下是一个 C 程序，它打印存储在其变量中的值 -

[现场演示](http://tpcg.io/jLUDNX)

```c
#include <stdio.h>

int main() {
   int a;
   int b;

   a = 10;
   b = 20;

   printf( "Value of a = %d\n", a );
   printf( "Value of b = %d\n", b );
}
```

执行上述程序时，会产生以下结果 -

```
Value of a = 10
Value of b = 20
```

您一定在上一章中见过`printf()`函数，我们用它来打印“Hello, World!”。这次，我们用它来打印变量的值。我们正在使用`%d`，它将替换为 `printf()` 语句中给定变量的值。我们可以使用单个 `printf()` 语句打印这两个值，如下所示 -

[现场演示](http://tpcg.io/n3avFP)

```c
#include <stdio.h>

int main() {
   int a;
   int b;

   a = 10;
   b = 20;

   printf( "Value of a = %d and value of b = %d\n", a, b );
}
```

执行上述程序时，会产生以下结果 -

```
Value of a = 10 and value of b = 20
```

如果你想在 C 编程中使用`浮点`变量，那么你必须使用`%f`而不是`%d`，如果你想打印字符值，那么你必须使用`%c`。同样，不同的数据类型可以使用不同的 `%` 和字符来打印。

### Java 中的变量

以下是用 Java 编程语言编写的等效程序。该程序将创建两个变量`a`和`b`，与 C 编程非常相似，它将在这些变量中分配 10 和 20，最后以两种方式打印这两个变量的值 -

[现场演示](http://tpcg.io/3anWpT)

```java
public class DemoJava {
   public static void main(String []args) {
      int a;
      int b;

      a = 10;
      b = 20;

      System.out.println("Value of a = " + a);
      System.out.println("Value of b = " + b);
      System.out.println("Value of a = " + a + " and value of b = " + b);     
   }
}
```

执行上述程序时，会产生以下结果 -

```
Value of a = 10
Value of b = 20
Value of a = 10 and value of b = 20
```

### Python 中的变量

以下是用 Python 编写的等效程序。该程序将创建两个变量`a`和`b`，同时为这些变量分配 10 和 20。

Python 不希望您在创建变量时指定数据类型，也无需提前创建变量。

[现场演示](http://tpcg.io/EkvhAy)

```python
a = 10
b = 20

print "Value of a = ", a
print "Value of b = ", b
print "Value of a = ", a, " and value of b = ", b
```

执行上述程序时，会产生以下结果 -

```
Value of a =  10
Value of b =  20
Value of a =  10  and value of b =  20
```

您可以在 C 和 Java 编程中使用以下语法来声明变量并同时赋值 -

[现场演示](http://tpcg.io/HHpLt8)

```c
#include <stdio.h>

int main() {
   int a = 10;
   int b = 20;

   printf( "Value of a = %d and value of b = %d\n", a, b );
}
```

执行上述程序时，会产生以下结果 -

```
Value of a = 10 and value of b = 20
```