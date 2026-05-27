# Swift - 决策

决策结构要求程序员指定一个或多个要由程序评估或测试的条件，以及在条件确定为 true 时要执行的一条或多条语句，以及可选的在条件确定为假时要执行的其他语句。

以下是大多数编程语言中典型决策结构的一般形式：

![决策](img/efa6d969344b33923f9d147809769c0b.png)

Swift 4 提供了以下类型的决策语句。单击以下链接查看其详细信息。

| 编号 | 声明及说明 |
|---|---|
| 1 | [`if` 语句](/swift/swift_if_statement.htm)：`if` 语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [`if...else` 语句](/swift/swift_if_else_statement.htm)：`if` 语句后面可以跟一个可选的 `else` 语句，该语句在布尔表达式为 `false` 时执行。 |
| 3 | [`if...else if...else` 语句](/swift/swift_if_else_if_else_statement.htm)：`if` 语句后面可以跟一个可选的 `else if...else` 语句，这对于使用单个 `if...else if` 语句测试各种条件非常有用。 |
| 4 | [嵌套 `if` 语句](/swift/swift_nested_if_statement.htm)：您可以在另一个 `if` 或 `else if` 语句中使用一个 `if` 或 `else if` 语句。 |
| 5 | [`switch` 语句](/swift/swift_switch_statement.htm)：`switch` 语句允许测试变量是否与值列表相等。 |

## 三元运算符

我们已经介绍了`条件运算符 ? :`，在上一章中可以用来替换`if...else`语句。它具有以下一般形式：

```
Exp1 ? Exp2 : Exp3;
```

其中 `Exp1`、`Exp2` 和 `Exp3` 是表达式。注意冒号的使用和位置。

三元运算符表达式的确定如下：`Exp1` 被求值。如果为真，则计算 `Exp2` 并成为整个三元表达式的值。如果 `Exp1` 为 `false`，则计算 `Exp3` 并且其值成为表达式的值。