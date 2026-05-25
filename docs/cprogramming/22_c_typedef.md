# C-类型定义

* * *

C 编程语言提供了一个名为**typedef**的关键字，您可以使用它为类型指定新名称。以下是为单字节数字定义术语**BYTE**的示例-

```
typedef unsigned char BYTE;

```

**例如**，在此类型定义之后，标识符 BYTE 可以用作类型 unsigned char 的缩写。。

```
BYTE  b1, b2;

```

按照惯例，这些定义使用大写字母，以提醒用户类型名称实际上是符号缩写，但您可以使用小写字母，如下所示 -

```
typedef unsigned char byte;

```

您也可以使用**typedef**为用户定义的数据类型命名。例如，您可以将 typedef 与结构一起使用来定义新的数据类型，然后使用该数据类型直接定义结构变量，如下所示 -

[*现场演示*](http://tpcg.io/EVQnfX) *```
#include <stdio.h>
#include <string.h>

typedef struct Books {
   char title[50];
   char author[50];
   char subject[100];
   int book_id;
} Book;

int main( ) {

   Book book;

   strcpy( book.title, "C Programming");
   strcpy( book.author, "Nuha Ali"); 
   strcpy( book.subject, "C Programming Tutorial");
   book.book_id = 6495407;

   printf( "Book title : %s\n", book.title);
   printf( "Book author : %s\n", book.author);
   printf( "Book subject : %s\n", book.subject);
   printf( "Book book_id : %d\n", book.book_id);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Book  title : C Programming
Book  author : Nuha Ali
Book  subject : C Programming Tutorial
Book  book_id : 6495407

```

## typedef 与#define

**#define**是一个 C 指令，也用于定义各种数据类型的别名，与**typedef**类似，但有以下区别 -

*   **typedef**仅限于为类型提供符号名称，因为**#define**也可用于定义值的别名，q.，您可以将 1 定义为 ONE 等。

*   **typedef**解释由编译器执行，而**#define**语句由预处理器处理。

以下示例显示如何在程序中使用#define -

[*现场演示*](http://tpcg.io/PVe4Ql) *```
#include <stdio.h>

#define TRUE  1
#define FALSE 0

int main( ) {
   printf( "Value of TRUE : %d\n", TRUE);
   printf( "Value of FALSE : %d\n", FALSE);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of TRUE : 1
Value of FALSE : 0

```**