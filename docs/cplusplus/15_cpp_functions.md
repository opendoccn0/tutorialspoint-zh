# C++ 函数

* * *

函数是一组共同执行任务的语句。每个 C++ 程序都至少有一个函数，即**main()**，并且所有最简单的程序都可以定义附加函数。

您可以将代码划分为单独的函数。如何在不同的函数之间划分代码取决于您，但逻辑上的划分通常是每个函数执行特定的任务。

函数**声明**告诉编译器函数的名称、返回类型和参数。函数**定义**提供了函数的实际主体。

C++ 标准库提供了许多您的程序可以调用的内置函数。例如，用于连接两个字符串的函数**strcat() 、用于将一个内存位置复制到另一位置的函数****memcpy()**以及更多函数。

函数有各种名称，例如方法、子例程或过程等。

## 定义函数

C++ 函数定义的一般形式如下 -

```
return_type function_name( parameter list ) {
   body of the function
}

```

C++ 函数定义由函数头和函数体组成。这是函数的所有部分 -

*   **返回类型**- 函数可以返回一个值。return_type是函数返回值的数据类型**。**有些函数执行所需的操作而不返回值。在本例中， return_type 是关键字**void**。

*   **函数名称**- 这是函数的实际名称。函数名和参数列表共同构成函数签名。

*   **参数**- 参数就像占位符。当调用函数时，您将一个值传递给参数。该值称为实际参数或参数。参数列表是指函数参数的类型、顺序和数量。参数可选；也就是说，函数可以不包含参数。

*   **函数体**- 函数体包含定义函数功能的语句集合。

## 例子

**以下是名为max()**的函数的源代码。该函数采用两个参数 num1 和 num2 并返回两者中最大的一个 -

```
// function returning the max between two numbers

int max(int num1, int num2) {
   // local variable declaration
   int result;

   if (num1 > num2)
      result = num1;
   else
      result = num2;

   return result; 
}

```

## 函数声明

函数**声明**告诉编译器函数名称以及如何调用该函数。函数的实际主体可以单独定义。

函数声明包含以下部分 -

```
return_type function_name( parameter list );

```

对于上面定义的函数 max()，以下是函数声明 -

```
int max(int num1, int num2);

```

参数名称在函数声明中并不重要，只需要它们的类型，因此以下也是有效的声明 -

```
int max(int, int);

```

当您在一个源文件中定义函数并在另一文件中调用该函数时，需要进行函数声明。在这种情况下，您应该在调用该函数的文件顶部声明该函数。

## 调用函数

创建 C++ 函数时，您需要定义该函数必须执行的操作。要使用函数，您必须调用或调用该函数。

当程序调用函数时，程序控制权将转移到被调用的函数。被调用函数执行定义的任务，当执行它的 return 语句或到达其函数结束右大括号时，它将程序控制权返回给主程序。

要调用函数，您只需传递所需的参数和函数名称，如果函数有返回值，则可以存储返回值。例如 -

[*现场演示*](http://tpcg.io/XuXfLz) *```
#include <iostream>
using namespace std;

// function declaration
int max(int num1, int num2);

int main () {
   // local variable declaration:
   int a = 100;
   int b = 200;
   int ret;

   // calling a function to get max value.
   ret = max(a, b);
   cout << "Max value is : " << ret << endl;

   return 0;
}

// function returning the max between two numbers
int max(int num1, int num2) {
   // local variable declaration
   int result;

   if (num1 > num2)
      result = num1;
   else
      result = num2;

   return result; 
}

```

我保留了 max() 函数和 main() 函数并编译了源代码。运行最终的可执行文件时，它将产生以下结果 -

```
Max value is : 200

```

## 函数参数

如果函数要使用参数，则它必须声明接受参数值的变量。这些变量称为函数的**形式参数。**

形式参数的Behave与函数内的其他局部变量类似，在进入函数时创建并在退出时销毁。

调用函数时，可以通过两种方式将参数传递给函数 -

| 先生编号 | 呼叫类型和描述 |
| 1 | [按价值呼叫](/cplusplus/cpp_function_call_by_value.htm "C++ 按值调用函数")此方法将参数的实际值复制到函数的形式参数中。在这种情况下，对函数内部参数所做的更改不会对参数产生影响。 |
| 2 | [通过指针调用](/cplusplus/cpp_function_call_by_pointer.htm "C++ 通过指针调用函数")此方法将参数的地址复制到形式参数中。在函数内部，地址用于访问调用中使用的实际参数。这意味着对参数所做的更改会影响参数。 |
| 3 | [通过参考调用](/cplusplus/cpp_function_call_by_reference.htm "C++ 通过引用调用函数")此方法将参数的引用复制到形式参数中。在函数内部，引用用于访问调用中使用的实际参数。这意味着对参数所做的更改会影响参数。 |

默认情况下，C++ 使用**按值调用**来传递参数。一般来说，这意味着函数中的代码不能更改用于调用该函数的参数，并且上述示例在调用 max() 函数时使用相同的方法。

## 参数的默认值

定义函数时，可以为最后一个参数指定默认值。如果调用函数时相应的参数留空，则将使用该值。

这是通过使用赋值运算符并为函数定义中的参数赋值来完成的。如果调用函数时未传递该参数的值，则使用默认给定值，但如果指定了值，则忽略该默认值并使用传递的值。考虑以下示例 -

[*现场演示*](http://tpcg.io/KoJLUN) *```
#include <iostream>
using namespace std;

int sum(int a, int b = 20) {
   int result;
   result = a + b;

   return (result);
}
int main () {
   // local variable declaration:
   int a = 100;
   int b = 200;
   int result;

   // calling a function to add the values.
   result = sum(a, b);
   cout << "Total value is :" << result << endl;

   // calling a function again as follows.
   result = sum(a);
   cout << "Total value is :" << result << endl;

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Total value is :300
Total value is :120

```**