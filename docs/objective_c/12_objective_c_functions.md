# Objective-C 函数

* * *

函数是一组共同执行任务的语句。每个 Objective-C 程序都有一个 C 函数，即**main()**，并且所有最简单的程序都可以定义附加函数。

您可以将代码划分为单独的函数。如何在不同的函数之间划分代码取决于您，但逻辑上的划分通常是让每个函数执行特定的任务。

函数**声明**告诉编译器函数的名称、返回类型和参数。函数**定义**提供了函数的实际主体。

基本上在 Objective-C 中，我们将函数称为方法。

Objective-C 基础框架提供了许多您的程序可以调用的内置方法。例如，方法**appendString()**将字符串附加到另一个字符串。

方法有多种名称，如函数、子例程或过程等。

## 定义方法

Objective-C 编程语言中方法定义的一般形式如下 -

```
- (return_type) method_name:( argumentType1 )argumentName1 
joiningArgument2:( argumentType2 )argumentName2 ... 
joiningArgumentn:( argumentTypen )argumentNamen {
   body of the function
}

```

*Objective-C 编程语言中的方法定义由方法头*和*方法体*组成。以下是方法的所有部分 -

*   **返回类型**- 方法可以返回一个值。return_type是函数返回值的数据类型**。**有些方法执行所需的操作而不返回值。在本例中， return_type 是关键字**void**。

*   **方法名称**- 这是方法的实际名称。方法名和参数列表共同构成方法签名。

*   **参数**- 参数就像占位符。当调用函数时，您将一个值传递给参数。该值称为实际参数或参数。参数列表是指方法的参数的类型、顺序和数量。参数是可选的；也就是说，方法可以不包含参数。

*   **连接参数**- 连接参数是为了使其更易于阅读并在调用时使其清晰。

*   **方法体**- 方法体包含定义该方法功能的语句集合。

## 例子

**以下是名为max()**的方法的源代码。此方法采用两个参数 num1 和 num2 并返回两者之间的最大值 -

```
/* function returning the max between two numbers */
- (int) max:(int) num1 secondNumber:(int) num2 {

   /* local variable declaration */
   int result;

   if (num1 > num2) {
      result = num1;
   } else {
      result = num2;
   }

   return result; 
}

```

## 方法声明

方法**声明**告诉编译器函数名称以及如何调用该方法。函数的实际主体可以单独定义。

方法声明包含以下部分 -

```
- (return_type) function_name:( argumentType1 )argumentName1 
joiningArgument2:( argumentType2 )argumentName2 ... 
joiningArgumentn:( argumentTypen )argumentNamen;

```

对于上面定义的函数 max()，以下是方法声明 -

```
-(int) max:(int)num1 andNum2:(int)num2;

```

当您在一个源文件中定义方法并在另一文件中调用该方法时，需要方法声明。在这种情况下，您应该在调用该函数的文件顶部声明该函数。

## 调用方法

创建 Objective-C 方法时，您需要定义该函数必须执行的操作。要使用方法，您必须调用该函数来执行定义的任务。

当程序调用函数时，程序控制权将转移到被调用的方法。被调用的方法执行定义的任务，并且当执行其返回语句或到达其函数结束右大括号时，它将程序控制权返回给主程序。

要调用方法，您只需传递所需的参数和方法名称，如果方法返回一个值，那么您可以存储返回值。例如 -

[*现场演示*](http://tpcg.io/ixDcS9) *```
#import <Foundation/Foundation.h>

@interface SampleClass:NSObject
/* method declaration */
- (int)max:(int)num1 andNum2:(int)num2;
@end

@implementation SampleClass

/* method returning the max between two numbers */
- (int)max:(int)num1 andNum2:(int)num2 {

   /* local variable declaration */
   int result;

   if (num1 > num2) {
      result = num1;
   } else {
      result = num2;
   }

   return result; 
}

@end

int main () {

   /* local variable definition */
   int a = 100;
   int b = 200;
   int ret;

   SampleClass *sampleClass = [[SampleClass alloc]init];

   /* calling a method to get max value */
   ret = [sampleClass max:a andNum2:b];

   NSLog(@"Max value is : %d\n", ret );
   return 0;
}

```

我保留了 max() 函数和 main() 函数并编译了源代码。运行最终的可执行文件时，它将产生以下结果 -

```
2013-09-07 22:28:45.912 demo[26080] Max value is : 200

```

## 函数参数

如果函数要使用参数，则它必须声明接受参数值的变量。这些变量称为函数的**形式参数。**

形式参数的Behave与函数内的其他局部变量类似，在进入函数时创建并在退出时销毁。

调用函数时，可以通过两种方式将参数传递给函数 -

| 先生。 | 呼叫类型和描述 |
| 1 | [按值调用](/objective_c/objective_c_function_call_by_value.htm "Objective-C 中按值调用函数")此方法将参数的实际值复制到函数的形式参数中。在这种情况下，对函数内部参数所做的更改不会对参数产生影响。 |
| 2 | [通过参考调用](/objective_c/objective_c_function_call_by_reference.htm "Objective-C 中通过引用调用函数")此方法将参数的地址复制到形式参数中。在函数内部，地址用于访问调用中使用的实际参数。这意味着对参数所做的更改会影响参数。 |

默认情况下，Objective-C 使用**按值调用**来传递参数。一般来说，这意味着函数中的代码不能更改用于调用该函数的参数，并且上述示例在调用 max() 函数时使用了相同的方法。*