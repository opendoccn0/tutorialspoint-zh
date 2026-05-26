# Excel DAX - 语法

如前所述，DAX 是一种公式语言，由运算符、值、函数和公式组成。在本章中，您将了解 DAX 语法。

DAX 语法可以分类为 -

*   [DAX 公式的语法](/excel_dax/excel_dax_syntax_for_dax_formulas.htm)
*   [DAX 命名要求](/excel_dax/excel_dax_naming_requirements.htm)
*   [DAX 特殊值](/excel_dax/excel_dax_special_values.htm)
*   [DAX 函数](/excel_dax/excel_dax_function.htm)
*   [DAX 运算符](/excel_dax/excel_dax_operator.htm)
*   [DAX 数据类型](/excel_dax/excel_dax_data_types.htm)

在继续学习 DAX 语法之前，您必须了解 Excel 公式和 DAX 公式之间的区别。

## Excel 公式和 DAX 公式之间的差异

DAX 公式与 Excel 公式类似，您可以在公式栏中键入它们。然而，两者之间存在一些重大差异。

| Excel公式 | DAX 公式 |
| --- | --- |
| Excel 公式在 Excel 窗口的公式栏中输入。 | DAX 公式在 Power Pivot 窗口的公式栏中键入。 |
| 在 Excel 公式中，您可以引用单个单元格或数组来获取数据。 | 在 DAX 公式中，您只能引用完整的表或数据列，即只能引用表和表中的字段。但是，如果您必须仅对部分列数据执行计算，则可以使用 DAX 函数来执行此操作，该函数会筛选并提供计算所需的唯一数据值。 |
| Excel 公式支持某些数据类型。 | DAX 提供比 Excel 更多的数据类型。因此，DAX 公式也可以使用其他数据类型。 |
| Excel 不支持任何隐式数据转换。 | DAX 在计算期间执行隐式数据类型转换。 |