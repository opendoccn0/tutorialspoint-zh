# Perl - 循环

可能存在这样的情况：您需要多次执行一段代码。一般来说，语句是按顺序执行的：首先执行函数中的第一个语句，然后执行第二个语句，依此类推。

编程语言提供了各种控制结构，允许更复杂的执行路径。

循环语句允许我们多次执行一条语句或一组语句，以下是大多数编程语言中循环语句的一般形式 -

![Perl 中的循环架构](img/8f55ea65c4176b2615d99eed624946a8.png)

Perl 编程语言提供以下类型的循环来处理循环要求。

| 先生。 | 循环类型和描述 |
| --- | --- |
| 1 | [while 循环](/perl/perl_while_loop.htm "Perl 中的 while 循环")当给定条件为真时，重复一个语句或一组语句。它在执行循环体之前测试条件。 |
| 2 | [直到循环](/perl/perl_until_loop.htm "Perl 中的until 循环")重复一个语句或一组语句，直到给定条件成立。它在执行循环体之前测试条件。 |
| 3 | [for循环](/perl/perl_for_loop.htm "Perl 中的 for 循环")多次执行一系列语句并缩写管理循环变量的代码。 |
| 4 | [foreach循环](/perl/perl_foreach_loop.htm "Perl 中的 foreach 循环")foreach 循环迭代普通列表值，并依次将变量 VAR 设置为列表的每个元素。 |
| 5 | [do...while 循环](/perl/perl_do_while_loop.htm "Perl 中的 do...while 循环")与 while 语句类似，只不过它测试循环体末尾的条件 |
| 6 | [嵌套循环](/perl/perl_nested_loops.htm "Perl 中的嵌套循环")您可以在任何另一个 while、for 或 do..while 循环中使用一个或多个循环。 |

## 循环控制语句

循环控制语句改变其正常顺序的执行。当执行离开作用域时，在该作用域中创建的所有自动对象都将被销毁。

Perl 支持以下控制语句。单击以下链接查看其详细信息。

| 先生。 | 控制语句和描述 |
| --- | --- |
| 1 | [下一个声明](/perl/perl_next_statement.htm "Perl 中的下一条语句")导致循环跳过其主体的其余部分并在重复之前立即重新测试其条件。 |
| 2 | [最后的陈述](/perl/perl_last_statement.htm "Perl 中的最后一条语句")终止循环语句并将执行转移到紧接着循环后面的语句。 |
| 3 | [继续声明](/perl/perl_continue_statement.htm "Perl 中的 continue 语句")一个 continue 块，它总是在条件即将再次被评估之前执行。 |
| 4 | [重做语句](/perl/perl_redo_statement.htm "Perl 中的重做语句")redo 命令重新启动循环块，而不再次评估条件。continue 块（如果有）不会被执行。 |
| 5 | [转到语句](/perl/perl_goto_statement.htm "Perl 中的 goto 语句")Perl 支持三种形式的 goto 命令：goto label、goto expr 和 goto &name。 |

## 无限循环

如果条件永远不会变为假，则循环将成为无限循环。`for`循环传统上用于此目的。由于构成`for`循环的三个表达式都不是必需的，因此您可以通过将条件表达式留空来创建无限循环。

```
#!/usr/local/bin/perl

for( ; ; ) {
   printf "This loop will run forever.\n";
}
```

您可以通过按 Ctrl + C 键终止上述无限循环。

当条件表达式不存在时，假定为真。您可能有一个初始化和增量表达式，但作为程序员，更常见的是使用 `for (;;)` 构造来表示无限循环。