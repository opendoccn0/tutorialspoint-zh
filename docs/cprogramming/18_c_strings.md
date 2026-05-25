# C - 弦乐

* * *

字符串实际上是一维字符数组，以**空**字符“\0”结尾。因此，以 null 结尾的字符串包含组成字符串的字符，后跟**null**。

以下声明和初始化创建一个由单词“Hello”组成的字符串。为了将空字符保留在数组末尾，包含该字符串的字符数组的大小比单词“Hello”中的字符数多 1。

```
char greeting[6] = {'H', 'e', 'l', 'l', 'o', '\0'};

```

如果遵循数组初始化规则，则可以将上述语句编写如下 -

```
char greeting[] = "Hello";

```

以下是上面定义的字符串在 C/C++ 中的内存表示 -

![C/C++ 中的字符串表示](img/af62b239d4c5250047443e51672d5a85.png)

实际上，您不会将*空*字符放置在字符串常量的末尾。C 编译器在初始化数组时会自动将“\0”放在字符串末尾。让我们尝试打印上面提到的字符串 -

[*现场演示*](http://tpcg.io/P0muN5) *```
#include <stdio.h>

int main () {

   char greeting[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
   printf("Greeting message: %s\n", greeting );
   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Greeting message: Hello

```

C 支持多种操作空终止字符串的函数 -

| 先生。 | 功能与目的 |
| 1 | **strcpy(s1, s2);**将字符串 s2 复制到字符串 s1 中。 |
| 2 | **strcat(s1, s2);**将字符串 s2 连接到字符串 s1 的末尾。 |
| 3 | **strlen(s1);**返回字符串 s1 的长度。 |
| 4 | **strcmp(s1, s2);**如果 s1 和 s2 相同，则返回 0；如果 s1<s2，则小于 0；如果 s1>s2，则大于 0。 |
| 5 | **strchr(s1, ch);**返回一个指向字符 ch 在字符串 s1 中第一次出现的位置的指针。 |
| 6 | **strstr(s1, s2);**返回指向字符串 s1 中第一次出现字符串 s2 的指针。 |

以下示例使用了一些上述函数 -

[*现场演示*](http://tpcg.io/VBA8Qx) *```
#include <stdio.h>
#include <string.h>

int main () {

   char str1[12] = "Hello";
   char str2[12] = "World";
   char str3[12];
   int  len ;

   /* copy str1 into str3 */
   strcpy(str3, str1);
   printf("strcpy( str3, str1) :  %s\n", str3 );

   /* concatenates str1 and str2 */
   strcat( str1, str2);
   printf("strcat( str1, str2):   %s\n", str1 );

   /* total lenghth of str1 after concatenation */
   len = strlen(str1);
   printf("strlen(str1) :  %d\n", len );

   return 0;
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
strcpy( str3, str1) :  Hello
strcat( str1, str2):   HelloWorld
strlen(str1) :  10

```**