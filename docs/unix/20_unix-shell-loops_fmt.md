# Unix / Linux - Shell 循环类型

* * *

在本章中，我们将讨论 Unix 中的 shell 循环。循环是一种功能强大的编程工具，使您能够重复执行一组命令。在本章中，我们将研究 shell 程序员可用的以下类型的循环：

*   [`while` 循环](/unix/while-loop.htm)
*   [`for` 循环](/unix/for-loop.htm)
*   [`until` 循环](/unix/until-loop.htm)
*   [`select` 循环](/unix/select-loop.htm)

您将根据情况使用不同的循环。例如，`while` 循环执行给定的命令，直到给定的条件保持为真；`until` 循环执行给定的命令，直到给定的条件变为真。

一旦您有了良好的编程实践，您将获得专业知识，从而开始根据情况使用适当的循环。这里，`while` 和 `for` 循环在大多数其他编程语言中都可用，例如 `C`、`C++` 和 `PERL` 等。

## 嵌套循环

所有循环都支持嵌套概念，这意味着您可以将一个循环放入另一个相似或不同的循环中。根据您的要求，这种嵌套最多可以无限次。

这是嵌套 `while` 循环的示例。其他循环可以根据编程要求以类似的方式嵌套。

## 嵌套 while 循环

可以将一个 `while` 循环用作另一个 `while` 循环体的一部分。

### 句法

```
while command1 ; # this is loop1, the outer loop
do
   Statement(s) to be executed if command1 is true

   while command2 ; # this is loop2, the inner loop
   do
      Statement(s) to be executed if command2 is true
   done

   Statement(s) to be executed if command1 is true
done
```

### 例子

这是循环嵌套的简单示例。让我们在之前数到九的循环中添加另一个倒数循环。

```
#!/bin/sh

a=0
while [ "$a" -lt 10 ]    # this is loop1
do
   b="$a"
   while [ "$b" -ge 0 ]  # this is loop2
   do
      echo -n "$b "
      b=`expr $b - 1`
   done
   echo
   a=`expr $a + 1`
done
```

这将产生以下结果。重要的是要注意 `echo -n` 在这里如何工作。这里 `-n` 选项让 `echo` 避免打印新行字符。

```
1 0
2 1 0
3 2 1 0
4 3 2 1 0
5 4 3 2 1 0
6 5 4 3 2 1 0
7 6 5 4 3 2 1 0
8 7 6 5 4 3 2 1 0
9 8 7 6 5 4 3 2 1 0
```