# Python XlsxWriter - 条件格式

Excel 使用`条件格式`根据用户定义的条件更改区域中单元格的外观。从条件格式菜单中，可以定义涉及各种类型值的条件。

![条件格式](img/1102c3a703b90a57f0db8b8e992b9bab.png)

在下面显示的工作表中，A 列具有不同的数字。小于 50 的数字以红色字体和灰色背景显示。

![条件格式1](img/8a6dfccad67d02a91a3e1dd28af870f8.png)

这是通过定义下面的条件格式规则来实现的 -

![条件格式2](img/3eb6a192eca10520c9f5569ee55f00b4.png)

## `conditional_format()` 方法

在XlsxWriter中，`Worksheet`类中定义了`conditional_format()`方法。为了实现上面显示的结果，调用`conditional_format()`方法，如以下代码所示 -

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data=[56,95,63,34,81,47,74,5,99,12]
row=0

for num in data:
   ws.write(row,0,num)
   row+=1
f1 = wb.add_format({'bg_color': '#D9D9D9', 'font_color': 'red'})
ws.conditional_format(
   'A1:A10',{
      'type':'cell', 'criteria':'<', 'value':50, 'format':f1
   }
)
wb.close()
```

## 参数

`conditional_format()`方法的第一个参数是单元格范围，第二个参数是条件格式选项的字典。

选项字典使用以下参数配置条件格式规则 -

`type`选项是必需参数。它的值可以是`cell`、`date`、`text`、`formula`等。每个参数都有子参数，例如`criteria`、`value`、`format`等。

*   `cell`类型是最常见的条件格式类型。当基于简单标准将格式应用于单元格时使用它。
*   `criteria`参数设置评估单元格数据的条件。除`between`和`not between`运算符之外的所有逻辑运算符都是`criteria`参数的可能值。
*   `value`参数是形成规则的条件的操作数。
*   `format`参数是`Format`对象（由`add_format()`方法返回）。这定义了应用于满足条件的单元格的格式化功能，例如字体、颜色等。

`date`类型与`cell`类型类似，并使用相同的`criteria`和`value`。但是，`value`参数应作为日期时间对象给出。

`text`类型指定Excel的“特定文本”样式条件格式。它用于使用`criteria`和`value`参数进行简单的字符串匹配。

### 例子

使用`formula`类型时，条件格式取决于用户定义的公式。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = [
   ['Anil', 45, 55, 50], ['Ravi', 60, 70, 80],
   ['Kiran', 65, 75, 85], ['Karishma', 55, 65, 45]
]   
for row in range(len(data)):
   ws.write_row(row,0, data[row])

f1 = wb.add_format({'font_color': 'blue', 'bold':True})

ws.conditional_format(
   'A1:D4',
   {
      'type':'formula', 'criteria':'=AVERAGE($B1:$D1)>60', 'value':50, 'format':f1
   })
wb.close()
```

### 输出

使用 MS Excel 打开生成的工作簿。我们可以看到满足上述条件的行根据格式对象以蓝色显示。条件格式规则管理器还显示我们在上面代码中设置的条件。

![参数](img/8ac8783513d0165876753ec4f5df65f7.png)