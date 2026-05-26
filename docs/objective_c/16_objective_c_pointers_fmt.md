# Objective-C 指针

Objective-C 中的指针学习起来既简单又有趣。一些 Objective-C 编程任务使用指针可以更轻松地执行，而其他任务（例如动态内存分配）如果不使用指针则无法执行。因此，要想成为一名完美的 Objective-C 程序员，学习指针就变得非常有必要了。让我们开始通过简单易行的步骤来学习它们。

如您所知，每个变量都是一个内存位置，并且每个内存位置都定义了其地址，可以使用“与”运算符（表示内存中的地址）来访问该地址。考虑以下示例，它将打印定义的变量的地址 -

[现场演示](http://tpcg.io/JKCYPY)

```objective-c
#import <Foundation/Foundation.h>

int main () {
   int  var1;
   char var2[10];

   NSLog(@"Address of var1 variable: %x\n", &var1 );
   NSLog(@"Address of var2 variable: %x\n", &var2 );

   return 0;
}
```

当上面的代码被编译并执行时，它会产生如下结果 -

```
2013-09-13 03:18:45.727 demo[17552] Address of var1 variable: 1c0843fc
2013-09-13 03:18:45.728 demo[17552] Address of var2 variable: 1c0843f0
```

所以，您了解了什么是内存地址以及如何访问它，所以概念的基础已经结束。现在让我们看看什么是指针。

## 什么是指针？

指针是一个变量，其值是另一个变量的地址，即内存位置的直接地址。与任何变量或常量一样，您必须先声明一个指针，然后才能使用它来存储任何变量地址。指针变量声明的一般形式是 -

```
type *var-name;
```

这里，`type`是指针的基类型；它必须是有效的 Objective-C 数据类型，并且`var-name`是指针变量的名称。用于声明指针的星号 `*` 与用于乘法的星号相同。然而，在此语句中，星号用于将变量指定为指针。以下是有效的指针声明 -

```
int    *ip;    /* pointer to an integer */
double *dp;    /* pointer to a double */
float  *fp;    /* pointer to a float */
char   *ch     /* pointer to a character */
```

所有指针的值的实际数据类型，无论是整数、浮点数、字符还是其他类型，都是相同的，都是表示内存地址的长十六进制数。不同数据类型的指针之间的唯一区别是指针所指向的变量或常量的数据类型。

## 如何使用指针？

有一些重要的操作，我们会经常借助指针来完成这些操作。(a)我们定义一个指针变量，(b)将变量的地址分配给指针，(c)最后访问指针变量中可用地址处的值。这是通过使用一元运算符`*`来完成的，该运算符返回位于其操作数指定的地址处的变量值。以下示例利用了这些操作 -

[现场演示](http://tpcg.io/4N4gHf)

```objective-c
#import <Foundation/Foundation.h>

int main () {
   int  var = 20;    /* actual variable declaration */
   int  *ip;         /* pointer variable declaration */
   ip = &var;       /* store address of var in pointer variable*/

   NSLog(@"Address of var variable: %x\n", &var  );

   /* address stored in pointer variable */
   NSLog(@"Address stored in ip variable: %x\n", ip );

   /* access the value using the pointer */
   NSLog(@"Value of *ip variable: %d\n", *ip );

   return 0;
}
```

当上面的代码被编译并执行时，它会产生如下结果 -

```
2013-09-13 03:20:21.873 demo[24179] Address of var variable: 337ed41c
2013-09-13 03:20:21.873 demo[24179] Address stored in ip variable: 337ed41c
2013-09-13 03:20:21.874 demo[24179] Value of *ip variable: 20
```

## Objective-C 中的 NULL 指针

如果您没有要分配的确切地址，则将 NULL 值分配给指针变量始终是一个好习惯。这是在变量声明时完成的。被赋值为 NULL 的指针称为**空**指针。

NULL 指针是在多个标准库中定义的值为零的常量。考虑以下程序 -

[现场演示](http://tpcg.io/KCWxqw)

```objective-c
#import <Foundation/Foundation.h>

int main () {
   int  *ptr = NULL;
   NSLog(@"The value of ptr is : %x\n", ptr  );
   return 0;
}
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
2013-09-13 03:21:19.447 demo[28027] The value of ptr is : 0
```

在大多数操作系统上，不允许程序访问地址 0 处的内存，因为该内存由操作系统保留。不过，内存地址0有特殊意义；它表明该指针无意指向可访问的内存位置。但按照惯例，如果指针包含空（零）值，则假定它不指向任何内容。

要检查空指针，可以使用 `if` 语句，如下所示 -

```
if(ptr)     /* succeeds if p is not null */
if(!ptr)    /* succeeds if p is null */
```

## Objective-C 指针详细信息

指针有很多但简单的概念，它们对于 Objective-C 编程非常重要。Objective-C 程序员应该清楚以下几个重要的指针概念：

| 先生。 | 概念与描述 |
| --- | --- |
| 1 | [Objective-C - 指针算术](/objective_c/objective_c_pointer_arithmetic.htm "Objective-C - 指针算术")可以在指针上使用四种算术运算符：`++`、`--`、`+`、`-` |
| 2 | [Objective-C - 指针数组](/objective_c/objective_c_array_of_pointers.htm "Objective-C - 指针数组")您可以定义数组来保存多个指针。 |
| 3 | [Objective-C - 指向指针的指针](/objective_c/objective_c_pointer_to_pointer.htm "Objective-C - 指向指针运算符的指针")Objective-C 允许你在指针上放置指针等等。 |
| 4 | [在 Objective-C 中传递函数指针](/objective_c/objective_c_passing_pointers_to_functions.htm "在 Objective-C 中传递函数指针")通过引用或通过地址传递参数都可以使被调用函数在调用函数中更改传递的参数。 |
| 5 | [从 Objective-C 中的函数返回指针](/objective_c/objective_c_return_pointer_from_functions.htm "从 Objective-C 中的函数返回指针")Objective-C 允许函数返回指向局部变量、静态变量和动态分配内存的指针。 |