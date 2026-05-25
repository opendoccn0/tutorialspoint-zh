# C - 变量参数

* * *

有时，您可能会遇到一种情况，当您想要一个函数时，该函数可以采用可变数量的参数，即参数，而不是预定义数量的参数。C 编程语言为这种情况提供了解决方案，您可以根据需要定义一个可以接受可变数量参数的函数。以下示例显示了此类函数的定义。

```
int func(int, ... ) {
   .
   .
   .
}

int main() {
   func(1, 2, 3);
   func(1, 2, 3, 4);
}

```

应该注意的是，函数**func()**的最后一个参数是省略号，即三个点 ( **...** )，而省略号之前的参数始终是一个**int**，它将表示传递的变量参数总数。要使用此类功能，您需要使用**stdarg.h**头文件，该文件提供函数和宏来实现变量参数的功能，并按照给定的步骤操作 -

*   定义一个函数，其最后一个参数为省略号，省略号之前的参数始终为**int**，表示参数的数量。

*   在函数定义中创建**va_list类型变量。**该类型在 stdarg.h 头文件中定义。

*   使用**int**参数和**va_start**宏将**va_list**变量初始化为参数列表。宏 va_start 在 stdarg.h 头文件中定义。

*   使用**va_arg**宏和**va_list**变量来访问参数列表中的每个项目。

*   使用宏**va_end**清理分配给**va_list**变量的内存。

现在让我们按照上述步骤写一个简单的函数，它可以接受可变数量的参数并返回它们的平均值 -

[*现场演示*](http://tpcg.io/lljlXP) *```
#include <stdio.h>
#include <stdarg.h>

double average(int num,...) {

   va_list valist;
   double sum = 0.0;
   int i;

   /* initialize valist for num number of arguments */
   va_start(valist, num);

   /* access all the arguments assigned to valist */
   for (i = 0; i < num; i++) {
      sum += va_arg(valist, int);
   }

   /* clean memory reserved for valist */
   va_end(valist);

   return sum/num;
}

int main() {
   printf("Average of 2, 3, 4, 5 = %f\n", average(4, 2,3,4,5));
   printf("Average of 5, 10, 15 = %f\n", average(3, 5,10,15));
}

```

当上面的代码被编译并执行时，它会产生以下结果。应该注意的是，函数**average()**已被调用两次，每次第一个参数表示传递的变量参数的总数。仅使用省略号来传递可变数量的参数。

```
Average of 2, 3, 4, 5 = 3.500000
Average of 5, 10, 15 = 10.000000

```*