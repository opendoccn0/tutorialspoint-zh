# Go - 决策

决策结构要求程序员指定一个或多个要由程序评估或测试的条件，以及如果确定条件为真则要执行的一个或多个语句，以及可选地如果条件确定则要执行的其他语句确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![Go 中的决策语句](img/d858b6a90b1d6c04f010f49e380a0516.png)

## Go 编程语言提供以下类型的决策语句

单击以下链接查看其详细信息。

| 先生编号 | 声明及说明 |
| --- | --- |
| 1 | [`if` 语句](/go/go_if_statement.htm "Go 中的 if 语句") 由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [`if...else` 语句](/go/go_if_else_statement.htm "Go 中的 if...else 语句") 后面可以跟一个可选的 `else` 语句，该语句在布尔表达式为 `false` 时执行。 |
| 3 | [嵌套 `if` 语句](/go/go_nested_if_statements.htm "Go 中的嵌套 if 语句") 您可以在另一个 `if` 或 `else if` 语句中使用一个 `if` 或 `else if` 语句。 |
| 4 | [`switch` 语句](/go/go_switch_statement.htm "Go 中的 switch 语句") 允许测试变量是否与值列表相等。 |
| 5 | [`select` 语句](/go/go_select_statement.htm "Go 中的 select 语句") 与 `switch` 语句类似，不同之处在于 `case` 语句指的是通道通信。 |

```
if (condVar > someVal) {console.log("xxx")}
```