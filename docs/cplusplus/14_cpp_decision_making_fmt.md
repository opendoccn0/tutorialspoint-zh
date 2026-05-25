# C++ 决策语句

决策结构要求程序员指定一个或多个要由程序评估或测试的条件，以及如果确定条件为真则要执行的一个或多个语句，以及可选地如果条件确定则要执行的其他语句确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![C++ 决策](img/c8fdcaaaddca95e7644c1f9ced87f3e0.png)

C++ 编程语言提供以下类型的决策语句。

| 先生编号 | 声明及说明 |
| --- | --- |
| 1 | [if 语句](/cplusplus/cpp_if_statement.htm "C++ if 语句")“`if`”语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [if...else 语句](/cplusplus/cpp_if_else_statement.htm "C++ if...else 语句")“`if`”语句后可以跟一个可选的“`else`”语句，该语句在布尔表达式为 false 时执行。 |
| 3 | [switch语句](/cplusplus/cpp_switch_statement.htm "C++ switch 语句")“`switch`”语句允许测试变量是否与值列表相等。 |
| 4 | [嵌套 if 语句](/cplusplus/cpp_nested_if.htm "C++ 嵌套 if 语句")您可以在另一个“`if`”或“`else if`”语句内使用一个“`if`”或“`else if`”语句。 |
| 5 | [嵌套 switch 语句](/cplusplus/cpp_nested_switch.htm "C++ 嵌套 switch 语句")您可以在另一个“`switch`”语句中使用一个“`switch`”语句。 |

## 条件运算符 ? :

我们已经介绍了[条件运算符“? :”](/cplusplus/cpp_conditional_operator.htm)在上一章中可以用来替换`if...else`语句。它具有以下一般形式 -

```
Exp1 ? Exp2 : Exp3;
```

`Exp1`、`Exp2` 和 `Exp3` 是表达式。注意冒号的使用和位置。

'?' 的值 表达式的确定如下：`Exp1` 被求值。如果为真，则计算 `Exp2` 并成为整个 '?' 的值 表达。如果 `Exp1` 为 false，则计算 `Exp3` 并且其值成为表达式的值。