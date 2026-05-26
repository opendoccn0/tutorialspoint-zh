# MATLAB - 决策

---

决策结构要求程序员指定程序要评估或测试的一个或多个条件，以及如果条件被确定为真则要执行的一条或多条语句，以及可选的如果条件成立则要执行的其他语句。条件被确定为假。

以下是大多数编程语言中典型决策结构的一般形式 -

![MATLAB 中的决策语句](img/c8169e4f4f46e71e80fd7a58a256a0dd.png)

MATLAB 提供以下类型的决策语句。单击以下链接查看其详细信息 -

| 序号 | 声明及说明 |
| :--- | :--- |
| 1 | [`if ... end` 语句](/matlab/if_end_statement_matlab.htm "MATLAB 中的 if end 语句")：`if ... end` 语句由一个布尔表达式后跟一个或多个语句组成。 |
| 2 | [`if...else...end` 语句](/matlab/if_else_statement_matlab.htm "MATLAB 中的 if...else 语句")：`if` 语句后面可以跟一个可选的 `else` 语句，该语句在布尔表达式为 `false` 时执行。 |
| 3 | [`if...elseif...elseif...else...end` 语句](/matlab/if_elseif_else_statement.htm "MATLAB 中的 if elseif else 语句")：`if` 语句后面可以跟一个（或多个）可选的 `elseif...` 和一个 `else` 语句，这对于测试各种条件非常有用。 |
| 4 | [嵌套 `if` 语句](/matlab/nested_if_statements_matlab.htm "MATLAB 中的嵌套 if 语句")：您可以在另一个 `if` 或 `elseif` 语句中使用一个 `if` 或 `elseif` 语句。 |
| 5 | [`switch` 语句](/matlab/switch_statement_matlab.htm "MATLAB 中的 switch 语句")：`switch` 语句允许测试变量是否与值列表相等。 |
| 6 | [嵌套 `switch` 语句](/matlab/nested_switch_statements_matlab.htm "MATLAB 中的嵌套 switch 语句")：您可以在另一个 `switch` 语句中使用一个 `switch` 语句。 |

```
if (condVar > someVal) {console.log("xxx")}
```