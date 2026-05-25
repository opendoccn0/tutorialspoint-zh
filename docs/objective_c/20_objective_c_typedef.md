# Objective-C 类型定义

* * *

Objective-C 编程语言提供了一个名为**typedef**的关键字，您可以使用它来为类型指定新名称。以下是为单字节数字定义术语**BYTE**的示例-

```
typedef unsigned char BYTE;

```

在该类型定义之后，标识符 BYTE 可以用作类型**unsigned char 的缩写，例如：**。

```
BYTE  b1, b2;

```

按照惯例，这些定义使用大写字母，以提醒用户类型名称实际上是符号缩写，但您可以使用小写字母，如下所示 -

```
typedef unsigned char byte;

```

您也可以使用**typedef**为用户定义的数据类型命名。例如，您可以将 typedef 与结构一起使用来定义新的数据类型，然后使用该数据类型直接定义结构变量，如下所示 -

[*现场演示*](http://tpcg.io/6Pi6rQ) *```
#import <Foundation/Foundation.h>

typedef struct Books {
   NSString *title;
   NSString *author;
   NSString *subject;
   int book_id;
} Book;

int main() {
   Book book;
   book.title = @"Objective-C Programming";
   book.author = @"TutorialsPoint";
   book.subject = @"Programming tutorial";
   book.book_id = 100;

   NSLog( @"Book title : %@\n", book.title);
   NSLog( @"Book author : %@\n", book.author);
   NSLog( @"Book subject : %@\n", book.subject);
   NSLog( @"Book Id : %d\n", book.book_id);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
2013-09-12 12:21:53.745 demo[31183] Book title : Objective-C Programming
2013-09-12 12:21:53.745 demo[31183] Book author : TutorialsPoint
2013-09-12 12:21:53.745 demo[31183] Book subject : Programming tutorial
2013-09-12 12:21:53.745 demo[31183] Book Id : 100

```

## typedef 与#define

#define是一个 Objective-C 指令，它也用于定义**各种**数据类型的别名，类似于**typedef**，但有以下区别 -

*   typedef仅限于为类型提供符号名称，而**#define**也可用于定义值的别名，例如可以将 1 定义为 ONE 等**。**

***   typedef解释由编译器执行，而**#define****语句**由预处理器处理。** 

 **以下是 #define 的最简单用法 -

[*现场演示*](http://tpcg.io/oDE3uh) *```
#import <Foundation/Foundation.h>

#define TRUE  1
#define FALSE 0

int main( ) {
   NSLog( @"Value of TRUE : %d\n", TRUE);
   NSLog( @"Value of FALSE : %d\n", FALSE);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
2013-09-12 12:23:37.993 demo[5160] Value of TRUE : 1
2013-09-12 12:23:37.994 demo[5160] Value of FALSE : 0

```****