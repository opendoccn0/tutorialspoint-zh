# C - 错误处理

* * *

因此，C 编程不提供对错误处理的直接支持，但作为一种系统编程语言，它以返回值的形式为您提供较低级别的访问。大多数 C 甚至 Unix 函数调用在发生任何错误时都会返回 -1 或 NULL 并设置错误代码**errno**。它被设置为全局变量并指示任何函数调用期间发生的错误。您可以在<error.h>头文件中找到定义的各种错误代码。

因此，C 程序员可以检查返回值，并根据返回值采取适当的操作。在初始化程序时将 errno 设置为 0 是一个很好的做法。值为 0 表示程序中没有错误。

## 错误号，perror()。和 strerror()

C 编程语言提供**perror()**和**strerror()**函数，可用于显示与**errno**关联的文本消息。

*   perror **()**函数显示您传递给它的字符串，后跟一个冒号、一个空格，然后是当前 errno 值的文本表示形式。

*   strerror **()**函数，返回指向当前 errno 值的文本表示形式的指针。

让我们尝试模拟错误情况并尝试打开一个不存在的文件。在这里，我使用这两个函数来显示用法，但您可以使用一种或多种方法来打印错误。第二个需要注意的要点是，您应该使用**stderr**文件流来输出所有错误。

```
#include <stdio.h>
#include <errno.h>
#include <string.h>

extern int errno ;

int main () {

   FILE * pf;
   int errnum;
   pf = fopen ("unexist.txt", "rb");

   if (pf == NULL) {

      errnum = errno;
      fprintf(stderr, "Value of errno: %d\n", errno);
      perror("Error printed by perror");
      fprintf(stderr, "Error opening file: %s\n", strerror( errnum ));
   } else {

      fclose (pf);
   }

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of errno: 2
Error printed by perror: No such file or directory
Error opening file: No such file or directory

```

## 除以零误差

一个常见的问题是，在除以任何数字时，程序员不会检查除数是否为零，最终会产生运行时错误。

下面的代码通过在除法之前检查除数是否为零来解决这个问题 -

[*现场演示*](http://tpcg.io/lrHoIf) *```
#include <stdio.h>
#include <stdlib.h>

main() {

   int dividend = 20;
   int divisor = 0;
   int quotient;

   if( divisor == 0){
      fprintf(stderr, "Division by zero! Exiting...\n");
      exit(-1);
   }

   quotient = dividend / divisor;
   fprintf(stderr, "Value of quotient : %d\n", quotient );

   exit(0);
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Division by zero! Exiting...

```

## 程序退出状态

如果程序在成功操作后退出，通常的做法是使用 EXIT_SUCCESS 值退出。这里，EXIT_SUCCESS是一个宏，它被定义为0。

如果您的程序中出现错误情况并且您要退出，那么您应该以状态 EXIT_FAILURE 退出，该状态定义为 -1。因此，让我们将上面的程序编写如下 -

[*现场演示*](http://tpcg.io/wcYnG9) *```
#include <stdio.h>
#include <stdlib.h>

main() {

   int dividend = 20;
   int divisor = 5;
   int quotient;

   if( divisor == 0) {
      fprintf(stderr, "Division by zero! Exiting...\n");
      exit(EXIT_FAILURE);
   }

   quotient = dividend / divisor;
   fprintf(stderr, "Value of quotient : %d\n", quotient );

   exit(EXIT_SUCCESS);
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of quotient : 4

```**