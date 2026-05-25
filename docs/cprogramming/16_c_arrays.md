# C-数组

* * *

数组是一种数据结构，可以存储相同类型元素的固定大小的顺序集合。数组用于存储数据的集合，但将数组视为相同类型的变量的集合通常更有用。

您可以声明一个数组变量（例如numbers）并使用numbers[0]、numbers[1]和...、numbers[99]来表示，而不是声明单个变量（例如number0、number1、...和number99）个体变量。数组中的特定元素通过索引来访问。

所有数组都由连续的内存位置组成。最低地址对应于第一个元素，最高地址对应于最后一个元素。

![C 中的数组](img/b4400e119edf58363fe5aaabc32b3a82.png)

## 声明数组

要在 C 中声明数组，程序员指定数组所需的元素类型和元素数量，如下所示 -

```
type arrayName [ arraySize ];

```

这称为*一维*数组。arraySize必须是大于零的整数常量，**类型**可以是任何有效的 C 数据类型**。**例如，要声明一个名为**Balance**的 double 类型的 10 元素数组，请使用以下语句 -

 ****```
double balance[10];

```

这里的*balance*是一个变量数组，足以容纳最多10个双精度数。

## 初始化数组

您可以在 C 中逐一初始化数组，也可以使用单个语句初始化数组，如下所示 -

```
double balance[5] = {1000.0, 2.0, 3.4, 7.0, 50.0};

```

大括号 { } 之间的值的数量不能大于我们为方括号 [ ] 之间的数组声明的元素数量。

如果省略数组的大小，则会创建一个足以容纳初始化的数组。因此，如果你写 -

```
double balance[] = {1000.0, 2.0, 3.4, 7.0, 50.0};

```

您将创建与上一个示例中完全相同的数组。以下是分配数组的单个元素的示例 -

```
balance[4] = 50.0;

```

上面的语句将数组中的第 5^(个元素赋值为 50.0。)所有数组都以 0 作为其第一个元素的索引，也称为基索引，数组的最后一个索引将是数组的总大小减 1。下面显示的是我们上面讨论的数组的图示 -

![阵列演示](img/aa96a2c51cf634e019c98290a1140cac.png)

## 访问数组元素

通过索引数组名称来访问元素。这是通过将元素的索引放在数组名称后面的方括号内来完成的。例如 -

```
double salary = balance[9];

```

上面的语句将从数组中取出第 10^(个元素并将值赋给 salary 变量。)以下示例展示了如何使用上述所有三个概念，即。声明、赋值和访问数组 -

[*现场演示*](http://tpcg.io/dhfplr) *```
#include <stdio.h>

int main () {

   int n[ 10 ]; /* n is an array of 10 integers */
   int i,j;

   /* initialize elements of array n to 0 */         
   for ( i = 0; i < 10; i++ ) {
      n[ i ] = i + 100; /* set element at location i to i + 100 */
   }

   /* output each array element's value */
   for (j = 0; j < 10; j++ ) {
      printf("Element[%d] = %d\n", j, n[j] );
   }

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Element[0] = 100
Element[1] = 101
Element[2] = 102
Element[3] = 103
Element[4] = 104
Element[5] = 105
Element[6] = 106
Element[7] = 107
Element[8] = 108
Element[9] = 109

```

## 数组详细信息

数组对于 C 来说很重要，应该需要更多的关注。C 程序员应该清楚以下与数组相关的重要概念 -

| 先生。 | 概念与描述 |
| 1 | [多维数组](/cprogramming/c_multi_dimensional_arrays.htm)C 支持多维数组。多维数组最简单的形式是二维数组。 |
| 2 | [将数组传递给函数](/cprogramming/c_passing_arrays_to_functions.htm)您可以通过指定不带索引的数组名称来将指向数组的指针传递给函数。 |
| 3 | [从函数返回数组](/cprogramming/c_return_arrays_from_function.htm)C 允许函数返回数组。 |
| 4 | [指向数组的指针](/cprogramming/c_pointer_to_an_array.htm)只需指定数组名称（无需任何索引）即可生成指向数组第一个元素的指针。 |*****