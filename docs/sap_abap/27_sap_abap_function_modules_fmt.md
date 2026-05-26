# SAP ABAP - 功能模块

功能模块构成了 SAP 系统的主要部分，因为多年来 SAP 一直使用功能模块来模块化代码，从而允许其自身、开发人员以及客户重用代码。功能模块是包含一组带有导入和导出参数的可重用语句的子程序。与 Include 程序不同，功能模块可以独立执行。SAP系统包含几个预定义的功能模块，可以从任何ABAP程序调用。功能组充当逻辑上属于在一起的多个功能模块的一种容器。例如，人力资源薪资系统的功能模块将被组合到一个功能组中。

要了解如何创建功能模块，必须探索功能构建器。您可以找到事务代码为 `SE37` 的函数生成器。只需键入带有通配符的功能模块名称的一部分即可演示搜索功能模块的方式。输入 `*金额*`，然后按 F4 键。

![创建功能模块](img/c31efb6c1d192a83a99cca52b03c7a4c.png)

搜索结果将显示在新窗口中。功能模块显示在蓝色背景的行中，其功能组显示在粉红色的行中。您可以使用对象导航器屏幕（事务 `SE80`）进一步查看功能组 `ISOC`。您可以看到功能模块的列表以及功能组中保存的其他对象。让我们考虑一下功能模块 `SPELL_AMOUNT`。该功能模块将数字转换为文字。

## 创建一个新程序

**步骤 1** - 转到事务 `SE38` 并创建一个名为 `Z_SPELLAMOUNT` 的新程序。

**步骤 2** - 输入一些代码，以便可以设置参数，在其中可以输入值并将其传递到功能模块。此处的文本元素 `text-001` 为“输入值”。

**步骤 3** - 要为此编写代码，请使用 `CTRL+F6`。此后，将出现一个窗口，其中“调用功能”是列表中的第一个选项。在文本框中输入 `spell_amount`，然后单击“继续”按钮。

![法术量计划](img/00e27288a7e76efb02f2b167f4997a68.png)

**步骤 4** - 自动生成一些代码。但我们需要增强 `IF` 语句，添加一段代码，向屏幕写入一条消息，表示“函数模块返回了一个值：`sy-subrc`”，并添加 `ELSE` 语句，以便在函数执行时写出正确的结果。模块成功。这里必须设置一个新变量来保存从功能模块返回的值。我们将其称为“结果”。

以下是代码 -
```
REPORT Z_SPELLAMOUNT. 
data result like SPELL.

selection-screen begin of line. 
selection-screen comment 1(15) text-001\.

parameter num_1 Type I. 
selection-screen end of line. 
CALL FUNCTION 'SPELL_AMOUNT' 
EXPORTING 
AMOUNT = num_1 
IMPORTING 
IN_WORDS = result.

IF SY-SUBRC <> 0\. 
   Write: 'Value returned is:', SY-SUBRC. 
else. 
   Write: 'Amount in words is:', result-word. 
ENDIF.
```

**步骤 5** - 功能模块返回的变量称为 `IN_WORDS`。在程序中设置相应的变量 `result`。通过使用 `LIKE` 语句来引用称为 `SPELL` 的结构来定义 `IN_WORDS`。

**步骤 6** - 保存、激活并执行程序。输入如下屏幕截图所示的值，然后按 F8。

![拼写量](img/e644ecbbb33cde5525925c2c0b8bc6ef.png)

上面的代码产生以下输出 -
```
Spelling the Amount 
Amount in words is: 
FIVE THOUSAND SIX HUNDRED EIGHTY
```