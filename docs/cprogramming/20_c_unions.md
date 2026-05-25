# C——工会

* * *

联合是 C 语言中的一种特殊数据类型，允许在同一内存位置存储不同的数据类型**。**您可以定义具有多个成员的联合，但在任何给定时间只有一个成员可以包含值。联合提供了一种将同一内存位置用于多种用途的有效方法。

## 定义联盟

要定义联合，必须以与定义结构时相同的方式使用**union语句。**union 语句为您的程序定义了一种具有多个成员的新数据类型。union 语句的格式如下 -

```
union [union tag] {
   member definition;
   member definition;
   ...
   member definition;
} [one or more union variables];  

```

**union标签**是可选的，每个成员定义都是普通的变量定义，如int i；或浮动 f；或任何其他有效的变量定义。在联合定义的末尾，最后一个分号之前，您可以指定一个或多个联合变量，但它是可选的。以下是定义名为 Data 的联合类型的方法，该类型具有三个成员 i、f 和 str -

```
union Data {
   int i;
   float f;
   char str[20];
} data;  

```

**现在，数据**类型的变量可以存储整数、浮点数或字符串。这意味着单个变量，即相同的内存位置，可以用于存储多种类型的数据。您可以根据需要在联合内使用任何内置或用户定义的数据类型。

联合体占用的内存将足够大，可以容纳联合体中最大的成员。例如，在上面的例子中，数据类型将占用20字节的内存空间，因为这是字符串可以占用的最大空间。以下示例显示上述联合占用的总内存大小 -

[*现场演示*](http://tpcg.io/5ndKkD) *```
#include <stdio.h>
#include <string.h>

union Data {
   int i;
   float f;
   char str[20];
};

int main( ) {

   union Data data;        

   printf( "Memory size occupied by data : %d\n", sizeof(data));

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Memory size occupied by data : 20

```

## 访问工会成员

要访问联合体的任何成员，我们使用**成员访问运算符 (.)**。成员访问运算符被编码为联合变量名称和我们希望访问的联合成员之间的句点。您可以使用关键字**union**来定义联合类型的变量。以下示例展示了如何在程序中使用联合 -

[*现场演示*](http://tpcg.io/KteThe) *```
#include <stdio.h>
#include <string.h>

union Data {
   int i;
   float f;
   char str[20];
};

int main( ) {

   union Data data;        

   data.i = 10;
   data.f = 220.5;
   strcpy( data.str, "C Programming");

   printf( "data.i : %d\n", data.i);
   printf( "data.f : %f\n", data.f);
   printf( "data.str : %s\n", data.str);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
data.i : 1917853763
data.f : 4122360580327794860452759994368.000000
data.str : C Programming

```

**在这里，我们可以看到 union 的i**和**f**成员的值被损坏，因为分配给变量的最终值已占用内存位置，这就是**str**成员的值打印得很好的原因。

现在让我们再次研究同一个示例，我们将一次使用一个变量，这是使用联合的主要目的 -

[*现场演示*](http://tpcg.io/1T4bqA) *```
#include <stdio.h>
#include <string.h>

union Data {
   int i;
   float f;
   char str[20];
};

int main( ) {

   union Data data;        

   data.i = 10;
   printf( "data.i : %d\n", data.i);

   data.f = 220.5;
   printf( "data.f : %f\n", data.f);

   strcpy( data.str, "C Programming");
   printf( "data.str : %s\n", data.str);

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
data.i : 10
data.f : 220.500000
data.str : C Programming

```

在这里，所有成员都打印得很好，因为一次使用一个成员。***