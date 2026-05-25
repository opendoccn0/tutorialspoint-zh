# C++ 数组

* * *

C++ 提供了一种数据结构，即**数组**，它存储相同类型元素的固定大小的顺序集合。数组用于存储数据的集合，但将数组视为相同类型的变量的集合通常更有用。

您可以声明一个数组变量（例如numbers）并使用numbers[0]、numbers[1]和...、numbers[99]来表示，而不是声明单个变量（例如number0、number1、...和number99）个体变量。数组中的特定元素通过索引来访问。

所有数组都由连续的内存位置组成。最低地址对应于第一个元素，最高地址对应于最后一个元素。

## 声明数组

要在 C++ 中声明数组，程序员需要指定数组所需的元素类型和元素数量，如下所示 -

```
type arrayName [ arraySize ];

```

这称为一维数组。arraySize必须是大于零的整数常量，**类型**可以是任何有效的 C++ 数据类型**。**例如，要声明一个名为 Balance 的 double 类型的 10 元素数组，请使用以下语句 -

 **```
double balance[10];

```

## 初始化数组

您可以逐一初始化 C++ 数组元素或使用单个语句，如下所示 -

```
double balance[5] = {1000.0, 2.0, 3.4, 17.0, 50.0};

```

大括号 { } 之间的值的数量不能大于我们为方括号 [ ] 之间的数组声明的元素数量。以下是分配数组的单个元素的示例 -

如果省略数组的大小，则会创建一个足以容纳初始化的数组。因此，如果你写 -

```
double balance[] = {1000.0, 2.0, 3.4, 17.0, 50.0};

```

您将创建与上一个示例中完全相同的数组。

```
balance[4] = 50.0;

```

上述语句将数组中第 5^(个元素的值指定为 50.0。)具有第 4^个索引的数组将是第 5^个，即最后一个元素，因为所有数组都将 0 作为其第一个元素的索引，也称为基索引。以下是我们上面讨论的同一数组的图示 -

![阵列演示](img/090fcaf7ee2a61d18dc2932d559b6f45.png)

## 访问数组元素

通过索引数组名称来访问元素。这是通过将元素的索引放在数组名称后面的方括号内来完成的。例如 -

```
double salary = balance[9];

```

上面的语句将从数组中取出第 10^(个元素并将该值分配给工资变量。)以下是一个示例，它将使用所有上述三个概念，即。声明、赋值和访问数组 -

[*现场演示*](http://tpcg.io/QRe4fY) *```
#include <iostream>
using namespace std;

#include <iomanip>
using std::setw;

int main () {

   int n[ 10 ]; // n is an array of 10 integers

   // initialize elements of array n to 0          
   for ( int i = 0; i < 10; i++ ) {
      n[ i ] = i + 100; // set element at location i to i + 100
   }
   cout << "Element" << setw( 13 ) << "Value" << endl;

   // output each array element's value                      
   for ( int j = 0; j < 10; j++ ) {
      cout << setw( 7 )<< j << setw( 13 ) << n[ j ] << endl;
   }

   return 0;
}

```

该程序使用**setw()**函数来格式化输出。当上面的代码被编译并执行时，它会产生以下结果 -

```
Element        Value
      0          100
      1          101
      2          102
      3          103
      4          104
      5          105
      6          106
      7          107
      8          108
      9          109

```

## C++ 中的数组

数组对于 C++ 很重要，应该需要更多的细节。C++ 程序员应该清楚以下几个重要概念 -

| 先生编号 | 概念与描述 |
| 1 | [多维数组](/cplusplus/cpp_multi_dimensional_arrays.htm "C++ 中的多维数组")C++ 支持多维数组。多维数组最简单的形式是二维数组。 |
| 2 | [指向数组的指针](/cplusplus/cpp_pointer_to_an_array.htm "C++ 中指向数组的指针")只需指定数组名称（无需任何索引）即可生成指向数组第一个元素的指针。 |
| 3 | [将数组传递给函数](/cplusplus/cpp_passing_arrays_to_functions.htm "在 C++ 中将数组作为参数传递给函数")您可以通过指定不带索引的数组名称来将指向数组的指针传递给函数。 |
| 4 | [从函数返回数组](/cplusplus/cpp_return_arrays_from_functions.htm "从 C++ 函数返回数组")C++ 允许函数返回数组。 |***