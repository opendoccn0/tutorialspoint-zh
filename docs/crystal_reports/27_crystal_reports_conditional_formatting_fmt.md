# Crystal Reports - 条件格式

## 要编写条件格式公式

要编写条件格式公式，请右键单击报表，然后单击格式化结果对象元素→选择要应用条件公式的属性→单击，它将打开公式工作室。

在公式文本窗格中编写公式，保存并关闭它。

![条件格式](img/ff7cd27d967a0ba3cf6236288a3a6a77.png)

## 在此示例中

在此示例中，如果您可以将大于 60000 的总价打印为绿色，将小于 60000 的总价打印为红色，则可以在公式工作室中传递。

![公式示例](img/8d3e59d4bfc58c415136d731a8b181a1.png)

![公式示例2](img/0d61001f9501709c9f02e10bde6b890a.png)

在此示例中，使用了 `crGreen`、`crRed`、`crBlack`。您还可以使用颜色常量的实际数值。

有三种常见的条件格式化函数：

*   `CurrentObjectValue`
*   `DefaultAttribute`
*   `GridRowColumnValue`

`DefaultAttribute` 可用于任何格式化公式，`CurrentObjectValue` 可用于要格式化对象值的任何格式化公式，`GridRowColumnValue` 可用于要在交叉表中格式化对象值的任何格式化公式。