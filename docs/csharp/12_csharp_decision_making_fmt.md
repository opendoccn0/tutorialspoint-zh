# C# - 决策

决策结构要求程序员指定程序要评估或测试的一个或多个条件，以及如果确定条件为真则要执行的一个或多个语句，以及可选地如果条件确定则要执行的其他语句确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![C# 中的决策语句](img/26e5a8e1cc85ab5ec4b6bd7405f81a98.png)

C# 提供以下类型的决策语句。单击以下链接查看其详细信息。

| 先生。 | 声明及说明 |
| --- | --- |
| 1 | [if 语句](/csharp/if_statement_in_csharp.htm "C# 中的 if 语句")`if`语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [if...else 语句](/csharp/if_else_statement_in_csharp.htm "C# 中的 if...else 语句")`if`语句后面可以跟一个可选的`else`语句，该语句在布尔表达式为 false 时执行。 |
| 3 | [嵌套 if 语句](/csharp/nested_if_statements_in_csharp.htm "C# 中的嵌套 if 语句")您可以在另一个`if`或`else if`语句中使用一个`if`或`else if`语句。 |
| 4 | [switch语句](/csharp/switch_statement_in_csharp.htm "C# 中的 switch 语句")`switch`语句允许测试变量是否与值列表相等。 |
| 5 | [嵌套 switch 语句](/csharp/nested_switch_statements_in_csharp.htm "C# 中的嵌套 switch 语句")您可以在另一个`switch`语句中使用一个`switch`语句。 |

## 这 ？： 操作员

我们已经介绍了条件运算符 `? :` 在上一章中可以用来替换`if...else`语句。它具有以下一般形式 -

```
Exp1 ? Exp2 : Exp3;
```

其中 `Exp1`、`Exp2` 和 `Exp3` 是表达式。注意冒号的使用和位置。

`?` 表达式的值确定如下：计算 `Exp1`。如果为真，则计算 `Exp2` 并成为整个 `?` 表达式的值。如果 `Exp1` 为 false，则计算 `Exp3` 并且其值成为表达式的值。