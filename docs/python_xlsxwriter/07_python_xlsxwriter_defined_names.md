# Python XlsxWriter - 定义的名称

* * *

在Excel中，可以通过用户定义的名称来标识单元格、公式或单元格区域，这些名称可以用作变量，使公式的定义易于理解。这可以使用Workbook 类的**Define_name()**方法来实现。

在下面的代码片段中，我们有一系列由数字组成的单元格。该范围已被命名为标记。

```
data=['marks',50,60,70, 'Total']
ws.write_row('A1', data)
wb.define_name('marks', '=Sheet1!$A$1:$E$1')

```

如果名称分配给单元格范围，则**Define_name()**方法的第二个参数是一个**字符串**，其中包含工作表名称，后跟“ **!** ”符号，然后是使用绝对寻址方案的单元格范围。在本例中，sheet1 中的范围**A1:E1**被命名为**标记**。

该名称可以在任何公式中使用。**例如，我们计算由名称marks标识**的范围内的数字总和。

```
ws.write('F1', '=sum(marks)')

```

**我们还可以在write_formula()**方法中使用命名单元格。在以下代码中，此方法用于计算利率为**Defined_name 的**金额的利息。

```
ws.write('B5', 10)
wb.define_name('rate', '=sheet1!$B$5')

ws.write_row('A5', ['Rate', 10])

data=['Amount',1000, 2000, 3000]
ws.write_column('A6', data)
ws.write('B6', 'Interest')
for row in range(6,9):
   ws.write_formula(row, 1, '= rate*$A{}/100'.format(row+1))

```

我们还可以使用**write_array_formula()**方法代替上面代码中的循环 -

```
ws.write_array_formula('D7:D9' , '{=rate/100*(A7:A9)}')

```

## 例子

**使用define_name()**方法的完整代码如下：

```
import xlsxwriter

wb = xlsxwriter.Workbook('ex2.xlsx')
ws = wb.add_worksheet()

data = ['marks',50,60,70, 'Total']
ws.write_row('A1', data)
wb.define_name('marks', '=Sheet1!$A$1:$E$1')
ws.write('F1', '=sum(marks)')

ws.write('B5', 10)
wb.define_name('rate', '=sheet1!$B$5')

ws.write_row('A5', ['Rate', 10])

data=['Amount',1000, 2000, 3000]
ws.write_column('A6', data)
ws.write('B6', 'Interest')

for row in range(6,9):
   ws.write_formula(row, 1, '= rate*$A{}/100'.format(row+1))

wb.close()

```

## 输出

运行上述程序并使用 Excel打开**ex2.xlsx 。**

![示例2 Xlsx](img/7c62d3ceaa94160c6628ce553d23bfbd.png)