# VBA - Excel 对象

* * *

使用 VBA 编程时，用户需要处理的重要对象很少。

*   应用对象
*   工作簿对象
*   工作表对象
*   范围对象

## 应用对象

应用程序对象由以下部分组成 -

*   应用程序范围的设置和选项。
*   返回顶级对象的方法，例如 `ActiveCell`、`ActiveSheet` 等。

### 例子

```
'Example 1 :
Set xlapp = CreateObject("Excel.Sheet") 
xlapp.Application.Workbooks.Open "C:\test.xls"

'Example 2 :
Application.Windows("test.xls").Activate

'Example 3:
Application.ActiveCell.Font.Bold = True
```

## 工作簿对象

`Workbook` 对象是 `Workbooks` 集合的成员，包含当前在 Microsoft Excel 中打开的所有 `Workbook` 对象。

### 例子

```
'Ex 1 : To close Workbooks
Workbooks.Close

'Ex 2 : To Add an Empty Work Book
Workbooks.Add

'Ex 3: To Open a Workbook
Workbooks.Open FileName:="Test.xls", ReadOnly:=True

'Ex : 4 - To Activate WorkBooks
Workbooks("Test.xls").Worksheets("Sheet1").Activate
```

## 工作表对象

`Worksheet` 对象是 `Worksheets` 集合的成员，包含工作簿中的所有 `Worksheet` 对象。

### 例子

```
'Ex 1 : To make it Invisible
Worksheets(1).Visible = False

'Ex 2 : To protect an WorkSheet
Worksheets("Sheet1").Protect password:=strPassword, scenarios:=True
```

## 范围对象

范围对象表示一个单元格、一行、一列或包含一个或多个连续单元格块的单元格选择。

```
'Ex 1 : To Put a value in the cell A5
Worksheets("Sheet1").Range("A5").Value = "5235"

'Ex 2 : To put a value in range of Cells
Worksheets("Sheet1").Range("A1:A4").Value = 5
```