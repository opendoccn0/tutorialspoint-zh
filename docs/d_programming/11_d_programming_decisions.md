# D 编程 - 决策

* * *

决策结构包含要评估的条件以及要执行的两组语句。如果条件为真，则执行一组语句；如果条件为假，则执行另一组语句。

以下是大多数编程语言中典型决策结构的一般形式 -

![D 中的决策陈述](img/d3426df8f75ba5ead9e4cfad55627e44.png)

D 编程语言将任何**非零**和**非空**值假定为**true**，如果它为零**或**null **，**则将其假定为**false**值。

D 编程语言提供以下类型的决策语句。

| 先生。 | 声明及说明 |
| 1 | [if 语句](/d_programming/d_programming_if_statement.htm "D 中的 if 语句")if**语句**由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [if...else 语句](/d_programming/d_programming_if_else_statement.htm "D 中的 if...else 语句")if**语句**后面可以跟一个可选的**else 语句**，该语句在布尔表达式为 false 时执行。 |
| 3 | [嵌套 if 语句](/d_programming/d_programming_nested_if_statements.htm "D 中的嵌套 if 语句")您可以在另一个**if**或**else if**语句中使用一个**if**或**else if**语句。 |
| 4 | [switch语句](/d_programming/d_programming_switch_statement.htm "D 中的 switch 语句")switch语句允许测试变量是否与值列表相等**。** |
| 5 | [嵌套 switch 语句](/d_programming/d_programming_nested_switch_statements.htm "D 中的嵌套 switch 语句")您可以在另一个**switch**语句中使用一个**switch**语句。 |

## 这 ？: D 中的运算符

我们已经介绍了**条件运算符 ? ：**在上一章中可以用来替换**if...else**语句。它具有以下一般形式

```
Exp1 ? Exp2 : Exp3;

```

其中 Exp1、Exp2 和 Exp3 是表达式。注意冒号的使用和位置。

的值？表达式确定如下 -

*   对 Exp1 进行评估。如果为真，则计算 Exp2 并成为整个 ? 的值。表达。

*   如果 Exp1 为 false，则计算 Exp3 并且其值成为表达式的值。