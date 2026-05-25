# C++ 中的存储类

存储类定义 C++ 程序中变量和/或函数的范围（可见性）和生命周期。这些说明符位于它们所修改的类型之前。有以下存储类，可以在C++程序中使用

*   `auto`
*   `register`
*   `static`
*   `extern`
*   `mutable`

## 自动存储类

`auto`存储类别是所有局部`变量`的默认存储类别。

```
{
   int mount;
   auto int month;
}
```

上面的例子定义了两个具有相同存储类别的变量，`auto`只能在函数内使用，即局部变量。

## 寄存器存储类

寄存器存储类用于定义应存储在寄存器而不是 RAM 中的局部`变量`。这意味着该变量的最大大小等于寄存器大小（通常是一个字），并且不能对其应用一元`&`运算符（因为它没有内存位置）。

```
{
   register int  miles;
}
```

该寄存器只能用于需要快速访问的变量，例如计数器。还应该注意的是，定义`register`并不意味着变量将存储在寄存器中。这意味着它可能存储在寄存器中，具体取决于硬件和实现限制。

## 静态存储类

静态存储类指示编译器在程序的生命周期内保持局部变量的存在，而不是在每次进入和离开作用域时创建和销毁它。因此，将局部变量设为静态可以让它们在函数调用之间保持其值。

`static`修饰符也可以应用于全局变量。完成此操作后，会导致该变量的范围仅限于声明它的文件。

在 C++ 中，当对类数据成员使用`static`时，它只会导致该成员的一个副本被该类的所有对象共享。

[现场演示](http://tpcg.io/20HjiV)

```
#include <iostream>

// Function declaration
void func(void);

static int count = 10; /* Global variable */

main() {
   while(count--) {
      func();
   }

   return 0;
}

// Function definition
void func( void ) {
   static int i = 5; // local static variable
   i++;
   std::cout << "i is " << i ;
   std::cout << " and count is " << count << std::endl;
}
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
i is 6 and count is 9
i is 7 and count is 8
i is 8 and count is 7
i is 9 and count is 6
i is 10 and count is 5
i is 11 and count is 4
i is 12 and count is 3
i is 13 and count is 2
i is 14 and count is 1
i is 15 and count is 0
```

## 外部存储类

`extern`存储类用于提供对所有程序文件可见的全局变量的引用。当您使用`extern`时，无法初始化变量，因为它所做的只是将变量名称指向先前定义的存储位置。

当您有多个文件并且定义了一个全局变量或函数，该变量或函数也将在其他文件中使用时，那么`extern`将在另一个文件中使用来引用已定义的变量或函数。只是为了理解`extern`用于在另一个文件中声明全局变量或函数。

当有两个或多个文件共享相同的全局变量或函数时，最常使用`extern`修饰符，如下所述。

### 第一个文件：main.cpp

```
#include <iostream>
int count ;
extern void write_extern();

main() {
   count = 5;
   write_extern();
}
```

### 第二个文件：support.cpp

```
#include <iostream>

extern int count;

void write_extern(void) {
   std::cout << "Count is " << count << std::endl;
}
```

这里，`extern`关键字用于在另一个文件中声明`count`。现在编译这两个文件如下 -

```
$g++ main.cpp support.cpp -o write
```

这将生成`write`可执行程序，尝试执行`write`并检查结果，如下所示 -

```
$./write
```

## 可变存储类

`mutable`说明符仅适用于类对象，本教程稍后将对此进行讨论。它允许对象的成员覆盖`const`成员函数。也就是说，`mutable`成员可以由`const`成员函数修改。