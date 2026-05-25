# Go - 函数

* * *

函数是一组共同执行任务的语句。每个 Go 程序都至少有一个函数，那就是**main()**。您可以将代码划分为单独的函数。如何在不同的函数之间划分代码取决于您，但从逻辑上讲，划分应该使每个函数执行特定的任务。

函数**声明**告诉编译器有关函数名称、返回类型和参数的信息。函数**定义**提供了函数的实际主体。

Go 标准库提供了许多您的程序可以调用的内置函数。例如，函数**len()**接受各种类型的参数并返回类型的长度。如果将字符串传递给它，该函数将返回字符串的长度（以字节为单位）。如果将数组传递给它，该函数将返回数组的长度。

函数也称为**方法、子例程**或**过程**。

## 定义函数

Go 编程语言中函数定义的一般形式如下 -

```
func function_name( [parameter list] ) [return_types]
{
   body of the function
}

```

Go 编程语言中的函数定义由*函数头*和*函数体*组成。这是函数的所有部分 -

*   **Func** - 它开始函数的声明。

*   **函数名称**- 这是函数的实际名称。函数名和参数列表共同构成函数签名。

*   **参数**- 参数就像占位符。当调用函数时，您将一个值传递给参数。该值称为实际参数或参数。参数列表是指函数参数的类型、顺序和数量。参数可选；也就是说，函数可以不包含参数。

*   **返回类型**- 函数可以返回值列表。return_types 是函数返回值的数据类型列表。有些函数执行所需的操作而不返回值。在这种情况下，return_type 不是必需的。

*   **函数体**- 它包含定义函数功能的语句集合。

## 例子

以下源代码显示了一个名为**max()**的函数。该函数采用两个参数 num1 和 num2 并返回两者之间的最大值 -

```
/* function returning the max between two numbers */
func max(num1, num2 int) int {
   /* local variable declaration */
   result int

   if (num1 > num2) {
      result = num1
   } else {
      result = num2
   }
   return result 
}

```

## 调用函数

创建 Go 函数时，您需要定义该函数必须执行的操作。要使用函数，您必须调用该函数来执行定义的任务。

当程序调用函数时，程序控制权转移给被调用的函数。被调用函数执行已定义的任务，当执行其返回语句或到达其函数结束右大括号时，它将程序控制权返回给主程序。

要调用函数，您只需传递所需的参数及其函数名称即可。如果函数返回一个值，那么您可以存储返回的值。例如 -

[*现场演示*](http://tpcg.io/H1UlcN) *```
package main

import "fmt"

func main() {
   /* local variable definition */
   var a int = 100
   var b int = 200
   var ret int

   /* calling a function to get max value */
   ret = max(a, b)

   fmt.Printf( "Max value is : %d\n", ret )
}

/* function returning the max between two numbers */
func max(num1, num2 int) int {
   /* local variable declaration */
   var result int

   if (num1 > num2) {
      result = num1
   } else {
      result = num2
   }
   return result 
}

```

我们保留了 max() 函数和 main() 函数并编译了源代码。运行最终的可执行文件时，它将产生以下结果 -

```
Max value is : 200

```

## 从函数返回多个值

Go 函数可以返回多个值。例如 -

[*现场演示*](http://tpcg.io/NLbaWX) *```
package main

import "fmt"

func swap(x, y string) (string, string) {
   return y, x
}
func main() {
   a, b := swap("Mahesh", "Kumar")
   fmt.Println(a, b)
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Kumar Mahesh

```

## 函数参数

如果函数要使用参数，则它必须声明接受参数值的变量。这些变量称为函数的**形式参数。**

形式参数的Behave与函数内的其他局部变量类似，在进入函数时创建并在退出时销毁。

调用函数时，可以通过两种方式将参数传递给函数 -

| 先生编号 | 呼叫类型和描述 |
| 1 | [按值调用](/go/go_function_call_by_value.htm "Go 中按值调用函数")此方法将参数的实际值复制到函数的形式参数中。在这种情况下，对函数内部参数所做的更改不会对参数产生影响。 |
| 2 | [通过参考调用](/go/go_function_call_by_reference.htm "Go 中通过引用调用函数")此方法将参数的地址复制到形式参数中。在函数内部，地址用于访问调用中使用的实际参数。这意味着对参数所做的更改会影响参数。 |

默认情况下，Go 使用按值调用来传递参数。一般来说，这意味着函数内的代码不能更改用于调用该函数的参数。上面的程序在调用max()函数时，使用了相同的方法。

## 功能使用

函数可以通过以下方式使用：

| 先生编号 | 函数使用及说明 |
| 1 | [功能即价值](/go/go_function_as_values.htm "函数作为值")函数可以动态创建并可以用作值。 |
| 2 | [函数闭包](/go/go_function_closures.htm "函数闭包")函数闭包是匿名函数，可以在动态编程中使用。 |
| 3 | [方法](/go/go_method.htm "方法")方法是带有接收器的特殊函数。 |**