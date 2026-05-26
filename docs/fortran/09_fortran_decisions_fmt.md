# Fortran - 决策

决策结构要求程序员指定要由程序评估或测试的一个或多个条件，以及如果条件被确定为真则要执行的一个或多个语句，以及可选的如果确定为真则要执行的其他语句条件被确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![决策](img/992d5ab17bc3ecab4b1210d7b3732ac3.png)

Fortran 提供以下类型的决策结构。

## Fortran 决策结构类型

| 先生编号 | 声明及说明 |
| --- | --- |
| 1 | [如果……则构建](/fortran/If_then_construct.htm)`if ...then...end if`语句由一个逻辑表达式后跟一个或多个语句组成。 |
| 2 | [如果...则...否则构造](/fortran/If_then_else_construct.htm)`if ...then`语句后面可以跟一个可选的 `else` 语句，该语句在逻辑表达式为 false 时执行。 |
| 3 | [if...else if...else 语句](/fortran/if_elseif_else_construct.htm)`if`语句构造可以具有一个或多个可选的`else-if`构造。当`if`条件失败时，执行紧随其后的`else-if`。当`else-if`也失败时，执行其后继`else-if`语句（如果有），依此类推。 |
| 4 | [嵌套 if 构造](/fortran/nested_if_construct.htm) 您可以在另一个 `if` 或 `else if`语句中使用一个 `if` 或 `else if` 语句。 |
| 5 | [选择案例构造](/fortran/select_case_construct.htm)`select case`语句允许测试变量是否与值列表相等。 |
| 6 | [嵌套选择案例构造](/fortran/nested_select_case_construct.htm)您可以在另一个`select case` 语句中使用一个 `select case`语句。 |

```
if (condVar > someVal) {console.log("xxx")}
```