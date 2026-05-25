# C - 变量

变量只不过是我们的程序可以操作的存储区域的名称。C中的每个变量都有一个特定的类型，它决定了变量内存的大小和布局；该内存中可以存储的值的范围；以及可以应用于变量的操作集。

变量的名称可以由字母、数字和下划线字符组成。它必须以字母或下划线开头。大写和小写字母是不同的，因为 C 区分大小写。基于上一章中解释的基本类型，将有以下基本变量类型 -

| 先生。 | 类型和描述 |
| --- | --- |
| 1 | `char` 通常是一个八位位组（一个字节）。它是一个整数类型。 |
| 2 | `int` 机器最自然的整数大小。 |
| 3 | `float` 单精度浮点值。 |
| 4 | `double` 双精度浮点值。 |
| 5 | `void` 代表没有类型。 |

C 编程语言还允许定义各种其他类型的变量，我们将在后续章节中介绍这些变量，例如枚举、指针、数组、结构体、联合等。在本章中，我们只研究基本变量类型。

## C 中的变量定义

变量定义告诉编译器在何处以及为变量创建多少存储空间。变量定义指定一种数据类型并包含该类型的一个或多个变量的列表，如下所示 -

```
type variable_list;
```

这里，`type` 必须是有效的 C 数据类型，包括 `char`、`w_char`、`int`、`float`、`double`、`bool` 或任何用户定义的对象；`variable_list` 可以由一个或多个以逗号分隔的标识符名称组成。这里显示了一些有效的声明 -

```
int    i, j, k;
char   c, ch;
float  f, salary;
double d;
```

该行 `int i, j, k;` 声明并定义变量 `i`、`j` 和 `k`；它指示编译器创建名为 `i`、`j` 和 `k` 的 `int` 类型变量。

变量可以在其声明中初始化（分配初始值）。初始化器由一个等号后跟一个常量表达式组成，如下所示 -

```
type variable_name = value;
```

一些例子是 -

```
extern int d = 3, f = 5;    // declaration of d and f.
int d = 3, f = 5;           // definition and initializing d and f.
byte z = 22;                // definition and initializes z.
char x = 'x';               // the variable x has the value 'x'.
```

对于没有初始化器的定义：具有静态存储持续时间的变量隐式初始化为 `NULL`（所有字节的值为 0）；所有其他变量的初始值均未定义。

## C 中的变量声明

变量声明向编译器保证存在具有给定类型和名称的变量，以便编译器可以继续进行进一步编译，而不需要有关该变量的完整详细信息。变量定义仅在编译时才有意义，编译器在链接程序时需要实际的变量定义。

当您使用多个文件并且在链接程序时可用的文件之一中定义变量时，变量声明非常有用。您将在任何地方使用关键字 `extern` 声明变量。尽管您可以在 C 程序中多次声明一个变量，但它只能在文件、函数或代码块中定义一次。

### 例子

尝试以下示例，其中变量已在顶部声明，但它们已在主函数内定义和初始化 -

[现场演示](http://tpcg.io/73XWiV)

```
#include <stdio.h>

// Variable declaration:
extern int a, b;
extern int c;
extern float f;

int main () {

   /* variable definition: */
   int a, b;
   int c;
   float f;

   /* actual initialization */
   a = 10;
   b = 20;

   c = a + b;
   printf("value of c : %d \n", c);

   f = 70.0/3.0;
   printf("value of f : %f \n", f);

   return 0;
}
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
value of c : 30
value of f : 23.333334
```

相同的概念适用于函数声明，您在声明时提供函数名称，而其实际定义可以在其他任何地方给出。例如 -

```
// function declaration
int func();

int main() {

   // function call
   int i = func();
}

// function definition
int func() {
   return 0;
}
```

## C 中的左值和右值

C 中有两种表达式 -

*   **左值** - 引用内存位置的表达式称为“左值”表达式。左值可以显示为赋值的左侧或右侧。
*   **右值** - 术语右值是指存储在内存中某个地址的数据值。右值是一个不能赋值的表达式，这意味着右值可以出现在赋值的右侧，但不能出现在左侧。

变量是左值，因此它们可能出现在赋值的左侧。数字文字是右值，因此它们可能不会被赋值，也不能出现在左侧。看看以下有效和无效的陈述 -

```
int g = 20; // valid statement

10 = 20; // invalid statement; would generate compile-time error
```