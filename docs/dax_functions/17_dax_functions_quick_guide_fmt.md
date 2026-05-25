# DAX 函数 - 快速指南

# DAX 函数 - 简介

`DAX`代表**数据分析表达式**。`DAX`是一种公式语言，是函数、运算符和常量的集合，可在公式或表达式中使用它们来计算并返回一个或多个值。`DAX`是与 `Microsoft Excel Power Pivot` 的数据模型和 `Microsoft Power BI` 关联的公式语言。

`DAX`不是一种编程语言，但它是一种公式语言，允许用户在计算列和计算字段（也称为度量）中定义自定义计算。`DAX`帮助您从数据模型中的现有数据创建新信息。`DAX`公式使您能够执行数据建模、数据分析，并将结果用于报告和决策。

要深入了解 `DAX`，请参阅本教程库中的教程 - `DAX`。

## 什么是 `DAX` 函数？

`DAX` 函数是 `DAX` 语言中提供的内置函数，使您能够对数据模型中的表中的数据执行各种操作。

`DAX` 函数使您能够在数据模型上执行常用的数据计算。某些 `DAX` 函数具有与 `Excel` 函数相同的名称和功能，但已被修改为使用 `DAX` 数据类型并可处理表和列，如下一节中重点介绍的那样。`DAX` 具有旨在处理关系数据并执行动态聚合的附加函数。

`DAX` 函数在使用 `DAX` 进行数据建模和报告方面发挥着重要作用。

## `Excel` 函数与 `DAX` 函数

`Excel`函数和`DAX`函数之间有一定的相似之处，也有一定的差异。以下是 `Excel` 函数和 `DAX` 函数之间的异同 -

### `Excel` 函数和 `DAX` 函数之间的相似之处

*   某些 `DAX` 函数与 `Excel` 函数具有相同的名称和相同的一般行为。
*   `DAX` 具有与 `Excel` 中的数组和向量查找函数类似的查找函数。

### `Excel` 函数和 `DAX` 函数之间的差异

*   `DAX` 函数已修改为接受不同类型的输入，并且某些 `DAX` 函数可能返回不同的数据类型。因此，尽管这些函数具有相同的名称，但您需要分别了解它们的用法。
*   如果没有进行必要的修改，则无法在 `Excel` 公式中使用 `DAX` 函数或在 `DAX` 公式中使用 `Excel` 函数。
*   `Excel` 函数采用单元格引用或单元格区域作为引用。`DAX` 函数从不将单元格引用或单元格区域作为引用，而是将列或表作为引用。
*   `Excel` 日期和时间函数返回一个整数，该整数将日期表示为序列号。`DAX` 日期和时间函数返回 `DAX` 中但 `Excel` 中不存在的日期时间数据类型。
*   `Excel` 没有返回表格的函数，但某些函数可以处理数组。许多 `DAX` 函数可以轻松引用完整的表和列来执行计算并返回表或值列。`DAX` 的这种功能增强了使用 `DAX` 的 `Power Pivot`、`Power View` 和 `Power BI` 的功能。
*   `DAX` 查找功能要求在各个表之间建立关系。

## `DAX` 参数命名约定

`DAX`具有标准参数名称，以方便使用和理解`DAX`函数。此外，您可以对参数名称使用某些前缀。如果前缀足够清晰，可以使用前缀本身作为参数名称。

您需要了解 `DAX` 参数命名约定，以便了解 `DAX` 函数的语法并正确使用所需参数的值。

有关详细信息，请参阅章节 - [`DAX` 参数命名约定。](/dax_functions/dax_parameter_naming_conventions.htm)

## `DAX` 函数的类型

`DAX` 支持以下类型的函数。

*   `DAX` 表值函数
    *   `DAX` 过滤器函数
    *   `DAX` 聚合函数
    *   `DAX` 时间智能函数
*   `DAX` 日期和时间函数
*   `DAX` 信息功能
*   `DAX` 逻辑函数
*   `DAX` 数学和三角函数
*   `DAX`其他功能
*   `DAX` 父函数和子函数
*   `DAX` 统计函数
*   `DAX` 文本函数
*   `DAX` 描述 结构 函数

### `DAX` 表值函数

许多 `DAX` 函数将表作为输入或输出表，或两者兼而有之。这些 `DAX` 函数称为 `DAX` 表值函数。由于表可以具有单个列，因此 `DAX` 表值函数也将单个列作为输入。您有以下类型的 `DAX` 表值函数 -

*   `DAX` 聚合函数
*   `DAX` 过滤器函数
*   `DAX` 时间智能功能

### `DAX` 聚合函数

`DAX` 聚合函数聚合表行上的任何表达式，并且在计算中非常有用。

有关详细信息，请参阅章节 - [`DAX` 聚合函数](/dax_functions/dax_functions_aggregation.htm)。

### `DAX` 过滤器函数

`DAX` 过滤器函数返回与当前行相关的列或表或值。您可以使用 `DAX` 过滤器函数返回特定数据类型、在相关表中查找值并按相关值进行过滤。`DAX` 查找函数通过使用表及其之间的关系来工作。`DAX` 过滤器函数使您能够操纵数据上下文以创建动态计算。

有关详细信息，请参阅章节 - [`DAX` 过滤器函数](/dax_functions/dax_functions_filter.htm)。

### `DAX` 时间智能函数

`DAX` 时间智能函数返回日期表或使用日期表来计算聚合。这些 `DAX` 函数使您能够使用时间段（包括日、月、季度和年）操作数据，从而帮助您创建支持商业智能分析需求的计算。

有关详细信息，请参阅章节 - [`DAX` 时间智能功能。](/dax_functions/dax_functions_time_intelligence.htm)

### `DAX` 日期和时间函数

`DAX` 日期和时间函数与 `Excel` 日期和时间函数类似。但是，`DAX` 日期和时间函数基于 `DAX` 的日期时间数据类型。

有关详细信息，请参阅章节 - [`DAX` 日期和时间函数](/dax_functions/dax_functions_date_time.htm)。

### `DAX` 信息功能

`DAX` 信息函数查看作为参数提供的单元格或行，并告诉您该值是否与预期类型匹配。

有关详细信息，请参阅章节 - [`DAX` 信息函数。](/dax_functions/dax_functions_information.htm)

### `DAX` 逻辑函数

`DAX` 逻辑函数返回有关表达式中的值的信息。例如，`DAX` `TRUE` 函数可让您知道正在计算的表达式是否返回 `TRUE` 值。

有关详细信息，请参阅章节 - [`DAX` 逻辑函数](/dax_functions/dax_functions_logical.htm)。

### `DAX` 数学和三角函数

`DAX` 数学和三角函数与 `Excel` 数学和三角函数非常相似。

有关详细信息，请参阅章节 - [`DAX` 数学和三角函数](/dax_functions/dax_functions_mathematical_trigonometric.htm)。

### `DAX` 父函数和子函数

`DAX` 父函数和子函数可用于管理在数据模型中作为父/子层次结构呈现的数据。

有关详细信息，请参阅章节 - [`DAX` 父函数和子函数](/dax_functions/dax_functions_parent_child.htm)。

### `DAX` 统计函数

`DAX` 统计函数与 `Excel` 统计函数非常相似。

有关详细信息，请参阅章节 - [`DAX` 统计函数](/dax_functions/dax_functions_statistical.htm)。

### `DAX` 文本函数

`DAX` 文本函数适用于表和列。使用 `DAX` `Text` 函数，您可以返回字符串的一部分、搜索字符串中的文本或连接字符串值。您还可以控制日期、时间和数字的格式。

有关详细信息，请参阅章节 - [`DAX` 文本函数](/dax_functions/dax_functions_text.htm)。

### `DAX`其他功能

这些 `DAX` 函数执行无法由大多数其他函数所属的任何类别定义的独特操作。

有关详细信息，请参阅章节 - [`DAX` 其他函数](/dax_functions/dax_functions_other.htm)。

### `DAX` 函数描述结构

如果必须在 `DAX` 公式中使用 `DAX` 函数，则需要详细了解该函数。你应该知道函数的语法、参数类型、函数返回什么等。

在本教程中，所有 `DAX` 函数都使用通用的函数描述结构，以便您可以有效地阅读和解释 `DAX` 函数。

有关详细信息，请参阅章节 - [`DAX` 函数描述结构](/dax_functions/dax_functions_description_structure.htm)。

# `DAX` 参数命名约定

`DAX`具有标准参数名称，以方便使用和理解`DAX`函数。此外，您可以对参数名称使用某些前缀。如果前缀足够清晰，可以使用前缀本身作为参数名称。

要了解 `DAX` 函数的语法并为相关 `DAX` 函数参数正确使用数据值，您需要了解 `DAX` 参数命名约定。

## 参数名称

以下是 `DAX` 标准参数名称 -

| 先生。 | 参数名称及说明 |
| --- | --- |
| 1 | **表达**返回单个标量值的任何 `DAX` 表达式，其中该表达式将被计算多次（针对每行/上下文）。 |
| 2 | **价值**任何返回单个标量值的 `DAX` 表达式，其中该表达式在所有其他操作之前仅计算一次。 |
| 3 | **桌子**返回数据表的任何 `DAX` 表达式。 |
| 4 | **表名**使用标准 `DAX` 语法的现有表的名称。它不能是一个表达式。 |
| 5 | **列名**使用标准 `DAX` 语法的现有列的的名称，通常是完全限定的。它不能是一个表达式。 |
| 6 | **姓名**将用于提供新对象名称的字符串常量。 |
| 7 | **命令**用于确定排序顺序的枚举。 |
| 8 | **领带**用于确定绑定值的处理的枚举。 |
| 9 | **类型**用于确定 `PathItem` 和 `PathItemReverse` 的数据类型的枚举。 |

## 为参数名称添加前缀或仅使用前缀

您可以使用前缀限定参数名称 -

*   前缀应该描述如何使用参数。
*   前缀的使用方式应避免参数的歧义读取。

例如，

*   **Result_ColumnName** - 指用于获取 `DAX` `LOOKUPVALUE ()` 函数中的结果值的现有列。
*   **Search_ColumnName** - 指用于在 `DAX` `LOOKUPVALUE ()` 函数中搜索值的现有列。

如果前缀足以清楚地描述参数，则可以省略参数名称并仅使用前缀。省略参数名称并仅使用前缀有时可以帮助避免读取过程中的混乱。

例如，考虑**DATE (Year_value, Month_value, Day_value)**。可以省略重复三次的参数名-值，写成`DATE（年、月、日）`。正如所见，通过仅使用前缀，该函数更具可读性。但是，有时为了清楚起见，必须提供参数名称和前缀。

例如，考虑**Year_columnName**。参数名称为 `ColumnName`，前缀为 `Year`。两者都需要让用户了解该参数需要引用现有的年份列。

# `DAX` 函数 - 描述结构

如果必须在 `DAX` 公式中使用 `DAX` 函数，则需要详细了解该函数。你应该知道函数的语法、参数类型、函数返回什么等。

为了使您能够了解如何读取和解释 `DAX` 函数，本教程使用统一的函数描述结构。

*   不同类型的 `DAX` 函数按 `DAX` 函数的类型名称分组为章节。
*   每一章都简要描述了相应类型的 `DAX` 函数的实用程序。
*   简短描述之后是与该章对应的 `DAX` 函数列表（`DAX` 函数的类型/类别）。
*   每个 `DAX` 函数名称都超链接到具有以下 `DAX` 函数描述结构的 `DAX` 函数详细信息 -
    *   描述
    *   句法
    *   参数
    *   返回值
    *   评论
    *   例子

以下部分解释了每个 `DAX` 函数说明中出现的每个标题。

## 描述

在“描述”部分中，您将了解 `DAX` 函数的含义及其用途。

如果`Excel` 2016中引入了`DAX`函数，这里同样会提到。（其余 `DAX` 函数存在于 `Excel` 2013 中。）

## 句法

在语法部分，您将了解确切的函数名称和相应的参数。

*   `DAX` 函数名称以大写字母给出。
*   `DAX` 函数名称后跟左括号。
*   每个参数都遵循标准 `DAX` 参数命名约定，并用尖括号括起来。
*   如果参数是可选的，则将其进一步括在方括号中。
*   参数之间用逗号分隔。
*   省略号...用于显示参数的可选重复次数。
*   函数语法以右括号结束。

## 例子

```
![句法](img/b28d8e17083051252467ed3826bb5013.png)
```

## 参数

在“参数”部分中，特定 `DAX` 函数的每个参数都列在表格中及其说明。例如，上面示例 `DAX` 函数 `SELECTCOLUMNS` 的参数如下表列出。

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | **桌子**表或返回表的 `DAX` 表达式。 |
| 2 | **姓名**为列指定的名称，用双引号引起来。 |
| 3 | **标量表达式**返回标量值（如列引用、整数或字符串值）的 `DAX` 表达式。 |

## 返回值

在“返回值”部分中，您将了解 `DAX` 函数将返回什么值及其数据类型。

## 评论

在备注部分，您将了解有关 `DAX` 函数的使用所需的任何额外信息。您还将了解潜在的错误及其原因。

## 例子

本节给出了 `DAX` 函数的使用示例。

**注意**- 当您使用参数的数据值编写 `DAX` 函数时，您将遵循以下给出的命名约定 -

*   表名称按其在数据模型中显示的方式指定。例如`销售`。
*   列名称是按照数据模型中显示的形式指定的，并用方括号将其括起来。
    例如，`[销售额]`
    *   建议对列使用完全限定名称，即列名以包含该列的表名作为前缀。
        例如，`销售额[销售额]`
    *   如果表名包含空格，则应将其用单引号括起来。
        例如，`“东部销售”[销售额]`
*   `DAX` 函数可以返回值的列或表，在这种情况下，需要将其用作另一个需要列或表的 `DAX` 函数的参数。

# `DAX` 函数 - 聚合

`DAX` 聚合函数聚合表行上的任何表达式，并且在计算中非常有用。

以下是 `DAX` 聚合函数 -

*   [`DAX` `ADDCOLUMNS` 函数](/dax_functions/dax_addcolumns_function.htm)
*   [`DAX` 平均函数](/dax_functions/dax_average_function.htm)
*   [`DAX` 平均函数](/dax_functions/dax_averagea_function.htm)
*   [`DAX` 平均函数](/dax_functions/dax_averagex_function.htm)
*   [`DAX` 计数函数](/dax_functions/dax_count_function.htm)
*   [`DAX` `COUNTA` 函数](/dax_functions/dax_counta_function.htm)
*   [`DAX` `COUNTAX` 函数](/dax_functions/dax_countax_function.htm)
*   [`DAX` `COUNTBLANK` 函数](/dax_functions/dax_countblank_function.htm)
*   [`DAX` `COUNTROWS` 函数](/dax_functions/dax_countrows_function.htm)
*   [`DAX` `COUNTX` 函数](/dax_functions/dax_countx_function.htm)
*   [`DAX` 交叉连接函数](/dax_functions/dax_crossjoin_function.htm)
*   [`DAX` `DISTINCTCOUNT` 函数](/dax_functions/dax_distinctcount_function.htm)
*   [`DAX` 生成函数](/dax_functions/dax_generate_function.htm)
*   [`DAX` `GENERATEALL` 函数](/dax_functions/dax_generateall_function.htm)
*   [`DAX` `MAX` 函数](/dax_functions/dax_max_function.htm)
*   [`DAX` `MAXA` 函数](/dax_functions/dax_maxa_function.htm)
*   [`DAX` 函数](/dax_functions/dax_maxx_function.htm)
*   [`DAX` 最小值函数](/dax_functions/dax_min_function.htm)
*   [`DAX` `MINA` 函数](/dax_functions/dax_mina_function.htm)
*   [`DAX` `MINX` 函数](/dax_functions/dax_minx_function.htm)
*   [`DAX` 产品功能](/dax_functions/dax_product_function.htm)
*   [`DAX` 乘积X 函数](/dax_functions/dax_productx_function.htm)
*   [`DAX` 行函数](/dax_functions/dax_row_function.htm)
*   [`DAX` `SELECTCOLUMNS` 函数](/dax_functions/dax_selectcolumns_function.htm)
*   [`DAX` `SUM` 函数](/dax_functions/dax_sum_function.htm)
*   [`DAX` 汇总函数](/dax_functions/dax_summarize_function.htm)
*   [带选项的 `DAX` `SUMMARIZE` 函数](/dax_functions/dax_summarize_function_with_options.htm)
*   [`DAX` `SUMX` 函数](/dax_functions/dax_sumx_function.htm)
*   [`DAX` `TOPN` 函数](/dax_functions/dax_topn_function.htm)

# DAX 函数 - 过滤器

您可以使用 DAX 过滤器函数返回特定数据类型、在相关表中查找值并按相关值进行过滤。查找函数通过使用表及其之间的关系来工作。过滤器函数使您能够操纵数据上下文以创建动态计算。

以下是 DAX 过滤器功能

*   [`DAX 添加商品功能`](/dax_functions/dax_addmissingitems_function.htm)
*   [`DAX 全部功能`](/dax_functions/dax_all_function.htm)
*   [`DAX ALLEXCEPT 函数`](/dax_functions/dax_allexcept_function.htm)
*   [`DAX ALLNOBLANKROW 函数`](/dax_functions/dax_allnoblankrow_function.htm)
*   [`DAX ALLSELECTED 函数`](/dax_functions/dax_allselected_function.htm)
*   [`DAX 计算函数`](/dax_functions/dax_calculate_function.htm)
*   [`DAX 计算表函数`](/dax_functions/dax_calculatetable_function.htm)
*   [`DAX 交叉过滤器功能`](/dax_functions/dax_crossfilter_function.htm)
*   [`DAX DISTINCT 函数`](/dax_functions/dax_distinct_function.htm)
*   [`DAX 早期函数`](/dax_functions/dax_earlier_function.htm)
*   [`DAX 最早函数`](/dax_functions/dax_earliest_function.htm)
*   [`DAX 过滤功能`](/dax_functions/dax_filter_function.htm)
*   [`DAX 过滤器功能`](/dax_functions/dax_filters_function.htm)
*   [`DAX HASONEFILTER 功能`](/dax_functions/dax_hasonefilter_function.htm)
*   [`DAX HASONEVALUE 函数`](/dax_functions/dax_hasonevalue_function.htm)
*   [`DAX 交叉过滤函数`](/dax_functions/dax_iscrossfiltered_function.htm)
*   [`DAX ISFILTERED 函数`](/dax_functions/dax_isfiltered_function.htm)
*   [`DAX KEEPFILTERS 函数`](/dax_functions/dax_keepfilters_function.htm)
*   [`DAX 相关函数`](/dax_functions/dax_related_function.htm)
*   [`DAX RELATEDTABLE 函数`](/dax_functions/dax_relatedtable_function.htm)
*   [`DAX 用户关系函数`](/dax_functions/dax_userelationship_function.htm)
*   [`DAX 值函数`](/dax_functions/dax_values_function.htm)

# DAX 函数 - 时间智能

DAX 时间智能功能使您能够使用时间段（包括日、月、季度和年）操作数据，从而帮助您创建支持商业智能分析需求的计算。

以下是 DAX 时间智能功能

*   [`DAX CLOSINGBALANCEMONTH 函数`](/dax_functions/dax_closingbalancemonth_function.htm)
*   [`DAX CLOSINGBALANCEQUARTER 函数`](/dax_functions/dax_closingbalancequarter_function.htm)
*   [`DAX CLOSINGBALANCEYEAR 函数`](/dax_functions/dax_closingbalanceyear_function.htm)
*   [`DAX DATEADD 函数`](/dax_functions/dax_dateadd_function.htm)
*   [`DAX 日期之间函数`](/dax_functions/dax_datesbetween_function.htm)
*   [`DAX DATESINPERIOD 函数`](/dax_functions/dax_datesinperiod_function.htm)
*   [`DAX DATESMTD 函数`](/dax_functions/dax_datesmtd_function.htm)
*   [`DAX DATESQTD 函数`](/dax_functions/dax_datesqtd_function.htm)
*   [`DAX DATESYTD 函数`](/dax_functions/dax_datesytd_function.htm)
*   [`DAX ENDOFMONTH 函数`](/dax_functions/dax_endofmonth_function.htm)
*   [`DAX ENDOFQUARTER 函数`](/dax_functions/dax_endofquarter_function.htm)
*   [`DAX ENDOFYEAR 函数`](/dax_functions/dax_endofyear_function.htm)
*   [`DAX FIRSTDATE 函数`](/dax_functions/dax_firstdate_function.htm)
*   [`DAX FIRSTNONBLANK 函数`](/dax_functions/dax_firstnonblank_function.htm)
*   [`DAX 最后日期函数`](/dax_functions/dax_lastdate_function.htm)
*   [`DAX LASTNONBLANK 函数`](/dax_functions/dax_lastnonblank_function.htm)
*   [`DAX NEXTDAY 函数`](/dax_functions/dax_nextday_function.htm)
*   [`DAX NEXTMONTH 函数`](/dax_functions/dax_nextmonth_function.htm)
*   [`DAX NEXTQUARTER 函数`](/dax_functions/dax_nextquarter_function.htm)
*   [`DAX NEXTYEAR 函数`](/dax_functions/dax_nextyear_function.htm)
*   [`DAX OPENINGBALANCEMONTH 函数`](/dax_functions/dax_openingbalancemonth_function.htm)
*   [`DAX OPENINGBALANCEQUARTER 函数`](/dax_functions/dax_openingbalancequarter_function.htm)
*   [`DAX OPENINGBALANCEYEAR 函数`](/dax_functions/dax_openingbalanceyear_function.htm)
*   [`DAX PARALLELPERIOD 函数`](/dax_functions/dax_parallelperiod_function.htm)
*   [`DAX PREVIOUSDAY 函数`](/dax_functions/dax_previousday_function.htm)
*   [`DAX PREVIOUSMONTH 函数`](/dax_functions/dax_previousmonth_function.htm)
*   [`DAX PREVIOUSQUARTER 函数`](/dax_functions/dax_previousquarter_function.htm)
*   [`DAX PREVIOUSYEAR 函数`](/dax_functions/dax_previousyear_function.htm)
*   [`DAX SAMEPERIODLASTYEAR 函数`](/dax_functions/dax_sameperiodlastyear_function.htm)
*   [`DAX STARTOFMONTH 函数`](/dax_functions/dax_startofmonth_function.htm)
*   [`DAX STARTOFQUARTER 函数`](/dax_functions/dax_startofquarter_function.htm)
*   [`DAX STARTOFYEAR 函数`](/dax_functions/dax_startofyear_function.htm)
*   [`DAX TOTALMTD 函数`](/dax_functions/dax_totalmtd_function.htm)
*   [`DAX TOTALQTD 函数`](/dax_functions/dax_totalqtd_function.htm)
*   [`DAX TOTALYTD 函数`](/dax_functions/dax_totalytd_function.htm)

# DAX 函数 - 日期和时间

DAX 日期和时间函数与 Excel 日期和时间函数类似。但是，DAX 日期和时间函数基于 DAX 日期时间数据类型。

以下是 DAX 日期和时间函数 -

*   [`DAX 日历功能`](/dax_functions/dax_calendar_function.htm)
*   [`DAX 日历自动功能`](/dax_functions/dax_calendarauto_function.htm)
*   [`DAX 日期函数`](/dax_functions/dax_date_function.htm)
*   [`DAX DATEDIFF 函数`](/dax_functions/dax_datediff_function.htm)
*   [`DAX 日期值函数`](/dax_functions/dax_datevalue_function.htm)
*   [`DAX DAY 函数`](/dax_functions/dax_day_function.htm)
*   [`DAX EDATE 函数`](/dax_functions/dax_edate_function.htm)
*   [`DAX EOMONTH 函数`](/dax_functions/dax_eomonth_function.htm)
*   [`DAX 小时函数`](/dax_functions/dax_hour_function.htm)
*   [`DAX 分钟函数`](/dax_functions/dax_minute_function.htm)
*   [`DAX 月份函数`](/dax_functions/dax_month_function.htm)
*   [`DAX NOW 函数`](/dax_functions/dax_now_function.htm)
*   [`DAX 第二函数`](/dax_functions/dax_second_function.htm)
*   [`DAX 时间函数`](/dax_functions/dax_time_function.htm)
*   [`DAX 时间值函数`](/dax_functions/dax_timevalue_function.htm)
*   [`DAX TODAY 函数`](/dax_functions/dax_today_function.htm)
*   [`DAX 工作日函数`](/dax_functions/dax_weekday_function.htm)
*   [`DAX 周数函数`](/dax_functions/dax_weeknum_function.htm)
*   [`DAX 年函数`](/dax_functions/dax_year_function.htm)
*   [`DAX YEARFRAC 函数`](/dax_functions/dax_yearfrac_function.htm)

# DAX 函数 - 信息

DAX 信息函数查看作为参数提供的值或列，并告诉您该值是否与预期类型匹配。

以下是 DAX 信息功能 -

*   [`DAX 包含函数`](/dax_functions/dax_contains_function.htm)
*   [`DAX 自定义数据函数`](/dax_functions/dax_customdata_function.htm)
*   [`DAX ISBLANK 函数`](/dax_functions/dax_isblank_function.htm)
*   [`DAX ISERROR 函数`](/dax_functions/dax_iserror_function.htm)
*   [`DAX ISEMPTY 函数`](/dax_functions/dax_isempty_function.htm)
*   [`DAX ISEVEN 函数`](/dax_functions/dax_iseven_function.htm)
*   [`DAX ISLOGICAL 函数`](/dax_functions/dax_islogical_function.htm)
*   [`DAX ISNONTEXT 函数`](/dax_functions/dax_isnontext_function.htm)
*   [`DAX ISNUMBER 函数`](/dax_functions/dax_isnumber_function.htm)
*   [`DAX ISODD 函数`](/dax_functions/dax_isodd_function.htm)
*   [`DAX ISONORAFTER 函数`](/dax_functions/dax_isonorafter_function.htm)
*   [`DAX ISTEXT 函数`](/dax_functions/dax_istext_function.htm)
*   [`DAX LOOKUPVALUE 函数`](/dax_functions/dax_lookupvalue_function.htm)
*   [`DAX 用户名函数`](/dax_functions/dax_username_function.htm)

# DAX 函数 - 逻辑

DAX 逻辑函数根据对相关参数执行的逻辑运算返回逻辑值 (TRUE/FALSE)。

以下是 DAX 逻辑函数 -

*   [`DAX 与函数`](/dax_functions/dax_and_function.htm)
*   [`DAX FALSE 函数`](/dax_functions/dax_false_function.htm)
*   [`DAX IF 函数`](/dax_functions/dax_if_function.htm)
*   [`DAX IFERROR 函数`](/dax_functions/dax_iferror_function.htm)
*   [`DAX NOT 函数`](/dax_functions/dax_not_function.htm)
*   [`DAX 或函数`](/dax_functions/dax_or_function.htm)
*   [`DAX 开关功能`](/dax_functions/dax_switch_function.htm)
*   [`DAX TRUE 函数`](/dax_functions/dax_true_function.htm)

# DAX函数

## 数学与三角函数

DAX数学和三角函数与Excel数学和三角函数非常相似。

以下是DAX数学和三角函数：

*   [`DAX ABS 功能`](/dax_functions/dax_abs_function.htm)
*   [`DAX ACOS 函数`](/dax_functions/dax_acos_function.htm)
*   [`DAX ACOSH 函数`](/dax_functions/dax_acosh_function.htm)
*   [`DAX ASIN 功能`](/dax_functions/dax_asin_function.htm)
*   [`DAX ASINH 函数`](/dax_functions/dax_asinh_function.htm)
*   [`DAX ATAN 函数`](/dax_functions/dax_atan_function.htm)
*   [`DAX ATANH 函数`](/dax_functions/dax_atanh_function.htm)
*   [`DAX 天花板函数`](/dax_functions/dax_ceiling_function.htm)
*   [`DAX COMBIN 函数`](/dax_functions/dax_combin_function.htm)
*   [`DAX COMBINA 函数`](/dax_functions/dax_combina_function.htm)
*   [`DAX COS 函数`](/dax_functions/dax_cos_function.htm)
*   [`DAX COSH 函数`](/dax_functions/dax_cosh_function.htm)
*   [`DAX 货币函数`](/dax_functions/dax_currency_function.htm)
*   [`DAX 度函数`](/dax_functions/dax_degrees_function.htm)
*   [`DAX 除法函数`](/dax_functions/dax_divide_function.htm)
*   [`DAX 偶数函数`](/dax_functions/dax_even_function.htm)
*   [`DAX EXP函数`](/dax_functions/dax_exp_function.htm)
*   [`DAX 事实函数`](/dax_functions/dax_fact_function.htm)
*   [`DAX 下限函数`](/dax_functions/dax_floor_function.htm)
*   [`DAX GCD 函数`](/dax_functions/dax_gcd_function.htm)
*   [`DAX INT 函数`](/dax_functions/dax_int_function.htm)
*   [`DAX ISO.CEILING 函数`](/dax_functions/dax_isoceiling_function.htm)
*   [`DAX 液晶模组功能`](/dax_functions/dax_lcm_function.htm)
*   [`DAX 闪电网络功能`](/dax_functions/dax_ln_function.htm)
*   [`DAX 日志功能`](/dax_functions/dax_log_function.htm)
*   [`DAX LOG10 函数`](/dax_functions/dax_log10_function.htm)
*   [`DAX MROUND 函数`](/dax_functions/dax_mround_function.htm)
*   [`DAX MOD功能`](/dax_functions/dax_mod_function.htm)
*   [`DAX 奇函数`](/dax_functions/dax_odd_function.htm)
*   [`DAX PERMUT 函数`](/dax_functions/dax_permut_function.htm)
*   [`DAX PI 函数`](/dax_functions/dax_pi_function.htm)
*   [`DAX 电源功能`](/dax_functions/dax_power_function.htm)
*   [`DAX 商函数`](/dax_functions/dax_quotient_function.htm)
*   [`DAX 弧度函数`](/dax_functions/dax_radians_function.htm)
*   [`DAX 兰德函数`](/dax_functions/dax_rand_function.htm)
*   [`DAX RANDBETWEEN 函数`](/dax_functions/dax_randbetween_function.htm)
*   [`DAX ROUND 函数`](/dax_functions/dax_round_function.htm)
*   [`DAX 舍入函数`](/dax_functions/dax_rounddown_function.htm)
*   [`DAX ROUNDUP 函数`](/dax_functions/dax_roundup_function.htm)
*   [`DAX 符号函数`](/dax_functions/dax_sign_function.htm)
*   [`DAX正弦函数`](/dax_functions/dax_sin_function.htm)
*   [`DAX SINH 函数`](/dax_functions/dax_sinh_function.htm)
*   [`DAX 平方函数`](/dax_functions/dax_sqrt_function.htm)
*   [`DAX SQRTPI 函数`](/dax_functions/dax_sqrtpi_function.htm)
*   [`DAX TAN 函数`](/dax_functions/dax_tan_function.htm)
*   [`DAX 正切函数`](/dax_functions/dax_tanh_function.htm)
*   [`DAX TRUNC 函数`](/dax_functions/dax_trunc_function.htm)

## 父函数和子函数

DAX父函数和子函数可用于管理在数据模型中作为父/子层次结构呈现的数据。

以下是DAX父函数和子函数：

*   [`DAX 路径函数`](/dax_functions/dax_path_function.htm)
*   [`DAX 路径包含函数`](/dax_functions/dax_pathcontains_function.htm)
*   [`DAX PATHITEM 函数`](/dax_functions/dax_pathitem_function.htm)
*   [`DAX PATHITEMREVERSE 函数`](/dax_functions/dax_pathitemreverse_function.htm)
*   [`DAX 路径长度函数`](/dax_functions/dax_pathlength_function.htm)

## 统计函数

DAX统计函数与Excel统计函数非常相似。

以下是DAX统计函数：

*   [`DAX BETA.DIST 函数`](/dax_functions/dax_betadist_function.htm)
*   [`DAX BETA.INV 函数`](/dax_functions/dax_betainv_function.htm)
*   [`DAX CHISQ.DIST 函数`](/dax_functions/dax_chisqdist_function.htm)
*   [`DAX CHISQ.DIST.RT 函数`](/dax_functions/dax_chisqdistrt_function.htm)
*   [`DAX CHISQ.INV 函数`](/dax_functions/dax_chisqinv_function.htm)
*   [`DAX CHISQ.INV.RT 函数`](/dax_functions/dax_chisqinvrt_function.htm)
*   [`DAX CONFIDENCE.NORM 函数`](/dax_functions/dax_confidencenorm_function.htm)
*   [`DAX CONFIDENCE.T 函数`](/dax_functions/dax_confidencet_function.htm)
*   [`DAX EXPON.DIST 函数`](/dax_functions/dax_expondist_function.htm)
*   [`DAX GEOMEAN 函数`](/dax_functions/dax_geomean_function.htm)
*   [`DAX GEOMEANX 函数`](/dax_functions/dax_geomeanx_function.htm)
*   [`DAX 中位数函数`](/dax_functions/dax_median_function.htm)
*   [`DAX MEDIANX 函数`](/dax_functions/dax_medianx_function.htm)
*   [`DAX PERCENTILE.EXC 函数`](/dax_functions/dax_percentileexc_function.htm)
*   [`DAX PERCENTILE.INC 函数`](/dax_functions/dax_percentileinc_function.htm)
*   [`DAX PERCENTILEX.EXC 函数`](/dax_functions/dax_percentilexexc_function.htm)
*   [`DAX PERCENTILEX.INC 函数`](/dax_functions/dax_percentilexinc_function.htm)
*   [`DAX POISSON.DIST 函数`](/dax_functions/dax_poissondist_function.htm)
*   [`DAX RANK.EQ 函数`](/dax_functions/dax_rankeq_function.htm)
*   [`DAX RANKX 函数`](/dax_functions/dax_rankx_function.htm)
*   [`DAX 样本函数`](/dax_functions/dax_sample_function.htm)
*   [`DAX STDEV.P 函数`](/dax_functions/dax_stdevp_function.htm)
*   [`DAX STDEV.S 函数`](/dax_functions/dax_stdevs_function.htm)
*   [`DAX STDEVX.P 函数`](/dax_functions/dax_stdevxp_function.htm)
*   [`DAX STDEVX.S 函数`](/dax_functions/dax_stdevxs_function.htm)
*   [`DAX VAR.P 函数`](/dax_functions/dax_varp_function.htm)
*   [`DAX VAR.S 函数`](/dax_functions/dax_vars_function.htm)
*   [`DAX VARX.P 函数`](/dax_functions/dax_varxp_function.htm)
*   [`DAX VARX.S 函数`](/dax_functions/dax_varxs_function.htm)
*   [`DAX XIRR 函数`](/dax_functions/dax_xirr_function.htm)
*   [`DAX XNPV 函数`](/dax_functions/dax_xnpv_function.htm)

## 文本函数

DAX文本函数适用于表和列。使用DAX Text函数，您可以返回字符串的一部分、搜索字符串中的文本或连接字符串值。您还可以控制日期、时间和数字的格式。

以下是DAX文本函数：

*   [`DAX 空白函数`](/dax_functions/dax_blank_function.htm)
*   [`DAX 代码功能`](/dax_functions/dax_code_function.htm)
*   [`DAX 连接函数`](/dax_functions/dax_concatenate_function.htm)
*   [`DAX CONCATATEX 函数`](/dax_functions/dax_concatenatex_function.htm)
*   [`DAX 精确函数`](/dax_functions/dax_exact_function.htm)
*   [`DAX 查找函数`](/dax_functions/dax_find_function.htm)
*   [`DAX 固定函数`](/dax_functions/dax_fixed_function.htm)
*   [`DAX 格式函数`](/dax_functions/dax_format_function.htm)
*   [`DAX 左函数`](/dax_functions/dax_left_function.htm)
*   [`DAX LEN 函数`](/dax_functions/dax_len_function.htm)
*   [`DAX 下线函数`](/dax_functions/dax_lower_function.htm)
*   [`DAX 中函数`](/dax_functions/dax_mid_function.htm)
*   [`DAX 替换函数`](/dax_functions/dax_replace_function.htm)
*   [`DAX REPT 函数`](/dax_functions/dax_rept_function.htm)
*   [`DAX 右函数`](/dax_functions/dax_right_function.htm)
*   [`DAX 搜索功能`](/dax_functions/dax_search_function.htm)
*   [`DAX 替代函数`](/dax_functions/dax_substitute_function.htm)
*   [`DAX TRIM 函数`](/dax_functions/dax_trim_function.htm)
*   [`DAX UPPER 函数`](/dax_functions/dax_upper_function.htm)
*   [`DAX 值函数`](/dax_functions/dax_value_function.htm)

## 其他函数

这些DAX函数执行大多数其他DAX函数所属的任何类别都无法定义的独特操作。

以下是DAX其他功能：

*   [`DAX EXCEPT 函数`](/dax_functions/dax_except_function.htm)
*   [`DAX GROUPBY 函数`](/dax_functions/dax_groupby_function.htm)
*   [`DAX 交集函数`](/dax_functions/dax_intersect_function.htm)
*   [`DAX NATURALINNERJOIN 函数`](/dax_functions/dax_naturalinnerjoin_function.htm)
*   [`DAX NATURALLEFTOUTERJOIN 函数`](/dax_functions/dax_naturalleftouterjoin_function.htm)
*   [`DAX SUMMARIZECOLUMNS 函数`](/dax_functions/dax_summarizecolumns_function.htm)
*   [`DAX 联合函数`](/dax_functions/dax_union_function.htm)
*   [`DAX VAR 函数`](/dax_functions/dax_var_function.htm)