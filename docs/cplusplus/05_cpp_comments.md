# C++ 中的注释

* * *

程序注释是可以包含在 C++ 代码中的解释性语句。这些注释可以帮助任何阅读源代码的人。所有编程语言都允许某种形式的注释。

C++ 支持单行和多行注释。C++ 编译器将忽略任何注释中可用的所有字符。

C++ 注释以 /* 开始，以 */ 结束。例如 -

```
/* This is a comment */

/* C++ comments can also
   * span multiple lines
*/

```

注释也可以以 // 开头，一直延伸到行尾。例如 -

[*现场演示*](http://tpcg.io/Q4esaC) *```
#include <iostream>
using namespace std;

main() {
   cout << "Hello World"; // prints Hello World

   return 0;
}

```

当上面的代码被编译时，它将忽略**//打印Hello World**，最终的可执行文件将产生以下结果 -

```
Hello World

```

在 /* 和 */ 注释中，// 字符没有特殊含义。在 // 注释中，/* 和 */ 没有特殊含义。因此，您可以将一种注释“嵌套”在另一种注释中。例如 -

```
/* Comment out printing of Hello World:

cout << "Hello World"; // prints Hello World

*/

```*