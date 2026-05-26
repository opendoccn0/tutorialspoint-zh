# Lua - 决策

***

决策结构要求程序员指定要由程序评估或测试的一个或多个条件，以及如果条件被确定为真则要执行的一个或多个语句，以及可选的如果确定为真则要执行的其他语句条件被确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![Lua 中的决策语句](img/00a9c1d2c979f2fe84378b5aa113371f.png)

Lua 编程语言将布尔`true`和`非 nil`值的任意组合假定为`true`，如果它是布尔`false`或`nil`，则将其假定为`false`值。需要注意的是，在 Lua 中，零将被视为`true`。

Lua 编程语言提供以下类型的决策语句。

| 序号 | 声明及说明 |
| :--- | :--- |
| 1 | [`if` 语句](/lua/if_statement_in_lua.htm "Lua中的if语句") `if`语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [`if...else` 语句](/lua/if_else_statement_in_lua.htm "Lua 中的 if...else 语句") `if`语句后面可以跟一个可选的`else`语句，该语句在布尔表达式为 false 时执行。 |
| 3 | [`嵌套 if` 语句](/lua/nested_if_statements_in_lua.htm "Lua 中的嵌套 if 语句") 您可以在另一个`if`或`else if`语句中使用一个`if`或`else if`语句。 |