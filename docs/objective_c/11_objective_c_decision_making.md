# Objective-C 决策

* * *

决策结构要求程序员指定一个或多个要由程序评估或测试的条件，以及如果确定条件为真则要执行的一个或多个语句，以及可选地如果条件确定则要执行的其他语句确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![Objective-C 中的决策语句](img/1684d1d4887e0df37aeedf6c585a662e.png)

Objective-C 编程语言将任何**非零**和**非空**值假定为**true**，如果它为零**或**null **，**则将其假定为**false**值。

Objective-C 编程语言提供以下类型的决策语句。单击以下链接查看其详细信息 -

| 先生。 | 声明及说明 |
| 1 | [if 语句](/objective_c/if_statement_in_objective_c.htm "Objective-C 中的 if 语句")if**语句**由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [if...else 语句](/objective_c/if_else_statement_in_objective_c.htm "Objective-C 中的 if...else 语句")if**语句**后面可以跟一个可选的**else 语句**，该语句在布尔表达式为 false 时执行。 |
| 3 | [嵌套 if 语句](/objective_c/nested_if_statements_in_objective_c.htm "Objective-C 中的嵌套 if 语句")您可以在另一个**if**或**else if**语句中使用一个**if**或**else if**语句。 |
| 4 | [switch语句](/objective_c/switch_statement_in_objective_c.htm "Objective-C 中的 switch 语句")switch语句允许测试变量是否与值列表相等**。** |
| 5 | [嵌套 switch 语句](/objective_c/nested_switch_statements_in_objective_c.htm "Objective-C 中的嵌套 switch 语句")您可以在另一个**switch**语句中使用一个**switch**语句。 |

## 这 ？： 操作员

我们已经介绍了**条件运算符 ? ：**在上一章中可以用来替换**if...else**语句。它具有以下一般形式 -

```
Exp1 ? Exp2 : Exp3;

```

其中 Exp1、Exp2 和 Exp3 是表达式。注意冒号的使用和位置。

的值？表达式的确定如下：Exp1 被求值。如果为真，则计算 Exp2 并成为整个 ? 的值。表达。如果 Exp1 为 false，则计算 Exp3 并且其值成为表达式的值。