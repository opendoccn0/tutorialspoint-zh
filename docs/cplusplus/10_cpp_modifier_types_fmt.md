# C++ 修饰符类型

---

C++ 允许`char`、`int`和`double`数据类型在其前面有修饰符。修饰符用于改变基本类型的含义，使其更准确地适应各种情况的需要。

此处列出了数据类型修饰符：

- `signed`
- `unsigned`
- `long`
- `short`

修饰符`signed`、`unsigned`、`long`和`short`可以应用于整数基类型。另外，`signed`和`unsigned`可以应用于`char`，`long`可以应用于`double`。

`signed`和`unsigned`修饰符也可以用作`long`修饰符或`short`修饰符的前缀。例如，`unsigned long int`。

C++ 允许使用速记符号来声明`unsigned`、`short`或`long`整型。您可以简单地使用单词`unsigned`、`short`或`long`，而不使用`int`。它自动暗示了`int`。例如，以下两个语句都声明无符号整型变量。

```
unsigned x;
unsigned int y;
```

要了解 C++ 解释有符号和无符号整数修饰符的方式之间的差异，您应该运行以下短程序：

[现场演示](http://tpcg.io/nWAgjz)

```
#include <iostream>
using namespace std;

/* This program shows the difference between
   * signed and unsigned integers.
*/
int main() {
   short int i;           // a signed short integer
   short unsigned int j;  // an unsigned short integer

   j = 50000;

   i = j;
   cout << i << " " << j;

   return 0;
}
```

运行该程序时，输出如下：

```
-15536 50000
```

上面的结果是因为将 50,000 表示为短无符号整数的位模式被短整型解释为 -15,536。

## C++ 中的类型限定符

类型限定符提供有关它们前面的变量的附加信息。

| 序号 | 限定词及含义 |
| :--- | :--- |
| 1 | **常量**：程序在执行期间不能更改`const`类型的对象。 |
| 2 | **易挥发的**：修饰符`volatile`告诉编译器变量的值可以以程序未明确指定的方式更改。 |
| 3 | **限制**：由`restrict`限定的指针最初是访问它所指向的对象的唯一方法。只有 C99 添加了一个名为`restrict`的新类型限定符。 |