# 计算机编程 - 数组

* * *

考虑我们需要存储五个整数的情况。**如果我们使用编程的简单变量和数据类型概念，那么我们需要五个int**数据类型的变量，程序将如下 -

[*现场演示*](http://tpcg.io/Z42r9E) *```
#include <stdio.h>

int main() {
   int number1;
   int number2;
   int number3;
   int number4;
   int number5;

   number1 = 10;      
   number2 = 20;   
   number3 = 30;   
   number4 = 40; 
   number5 = 50;     

   printf( "number1: %d\n", number1);
   printf( "number2: %d\n", number2);
   printf( "number3: %d\n", number3);
   printf( "number4: %d\n", number4);
   printf( "number5: %d\n", number5);
}

```

这很简单，因为我们只需存储五个整数。现在假设我们必须存储 5000 个整数。我们要使用 5000 个变量吗？

为了处理这种情况，几乎所有编程语言都提供了一个称为**数组**的概念。数组是一种数据结构，可以存储相同数据类型的固定大小的元素集合。数组用于存储数据的集合，但将数组视为相同类型的变量的集合通常更有用。

您无需声明单个变量，例如 number1、number2、...、number99，只需声明一个整数类型的数组变量**number**并使用 number1[0]、number1[1] 和 ..., number1[99] 即可代表个体变量。这里，0、1、2、.....99 是与**var变量关联的****索引**，它们用于表示数组中可用的各个元素。

 **所有数组都由连续的内存位置组成。最低地址对应于第一个元素，最高地址对应于最后一个元素。

![C 中的数组](img/95ddc8db6f3f4aad6080e037326ee5e7.png)

## 创建数组

要在 C 中创建数组变量，程序员需要指定元素的类型以及要存储在该数组中的元素数量。下面给出了在 C 编程中创建数组的简单语法 -

```
type arrayName [ arraySize ];

```

这称为*一维*数组。arraySize必须是大于零的整数常量，**类型**可以是任何有效的 C 数据类型**。**例如，现在要声明一个名为**number**的 10 元素数组，类型为**int**，请使用以下语句 -

 ******```
int number[10];

```

这里，*number*是一个变量数组，最多足以容纳10个整数。

## 初始化数组

您可以在 C 中逐一初始化数组，也可以使用单个语句初始化数组，如下所示 -

```
int number[5] = {10, 20, 30, 40, 50};

```

大括号 { } 之间的值的数量不能大于我们为方括号 [ ] 之间的数组声明的元素数量。

如果省略数组的大小，则会创建一个足以容纳初始化的数组。因此，如果你写 -

```
int number[] = {10, 20, 30, 40, 50};

```

您将创建与上一个示例中完全相同的数组。以下是分配数组的单个元素的示例 -

```
number[4] = 50;

```

上面的语句将数组中第 5 个元素的值分配为 50。所有数组都以 0 作为其第一个元素的索引，也称为基索引，数组的最后一个索引将是数组的总大小减去1\. 下图显示了我们上面讨论的数组的图示 -

![阵列演示](img/d2db647bbf94e36a8898491225ff6e64.png)

## 访问数组元素

通过索引数组名称来访问元素。这是通过将元素的索引放在数组名称后面的方括号内来完成的。例如 -

```
int var = number[9];

```

上面的语句将从数组中取出第 10 个元素并将值赋给**var**变量。以下示例使用了所有上述三个概念，即。创建、分配和访问数组 -

[*现场演示*](http://tpcg.io/YcOUEN) *```
#include <stdio.h>

int main () {
   int number[10]; /* number is an array of 10 integers */
   int i = 0;

   /* Initialize elements of array n to 0 */         
   while( i < 10 ) {

      /* Set element at location i to i + 100 */
      number[ i ] = i + 100;
      i = i + 1;
   }

   /* Output each array element's value */
   i = 0;
   while( i < 10 ) {

      printf("number[%d] = %d\n", i, number[i] );
      i = i + 1;
   }

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
number[0] = 100
number[1] = 101
number[2] = 102
number[3] = 103
number[4] = 104
number[5] = 105
number[6] = 106
number[7] = 107
number[8] = 108
number[9] = 109

```

## Java 中的数组

以下是用 Java 编写的等效程序。**Java 支持数组，但在 Java 中使用new**运算符创建数组的方式略有不同。

您可以尝试执行以下程序来查看输出，该输出必须与上面的 C 示例生成的结果相同。

[*现场演示*](http://tpcg.io/BDF4Hp) *```
public class DemoJava {
   public static void main(String []args) {
      int[] number = new int[10];
      int i = 0;

      while( i < 10 ) {

         number[ i ] = i + 100;
         i = i + 1;
      }

      i = 0;
      while( i < 10 ) {
         System.out.format( "number[%d] = %d\n", i, number[i] );
         i = i + 1;
      }
   }
}

```

执行上述程序时，会产生以下结果 -

```
number[0] = 100
number[1] = 101
number[2] = 102
number[3] = 103
number[4] = 104
number[5] = 105
number[6] = 106
number[7] = 107
number[8] = 108
number[9] = 109

```

## Python 中的数组（列表）

Python 没有数组的概念，相反，Python 提供了另一种称为**list 的**数据结构，它提供与任何其他语言中的数组类似的功能。

以下是用 Python 编写的等效程序 -

[*现场演示*](http://tpcg.io/RM1tnm) *```
# Following defines an empty list.
number = []
i = 0

while i < 10:
   # Appending elements in the list
   number.append(i + 100)
   i = i + 1

i = 0
while i < 10:
   # Accessing elements from the list
   print "number[", i,  "] = ", number[ i ]
   i = i + 1

```

执行上述程序时，会产生以下结果 -

```
number[ 0 ] =  100
number[ 1 ] =  101
number[ 2 ] =  102
number[ 3 ] =  103
number[ 4 ] =  104
number[ 5 ] =  105
number[ 6 ] =  106
number[ 7 ] =  107
number[ 8 ] =  108
number[ 9 ] =  109

```************