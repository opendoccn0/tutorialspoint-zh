# Python XlsxWriter - 折线图

* * *

一条线显示了一系列沿 X 轴的线连接的数据点。它是一个独立轴，因为 X 轴上的值不依赖于垂直 Y 轴。

Y 轴是从属轴，因为它的值取决于 X 轴，并且结果是水平前进的线。

## 使用 XlsxWriter 折线图

要使用 XlsxWriter 以编程方式生成**折线图**，我们使用**add_series()**。图表对象的类型定义为“ **line** ”。

### 例子

在下面的示例中，我们将绘制**折线图**，​​显示两种产品在六个月内的销售数据。**使用add_series()**方法将与产品 A 和产品 B 的销售数据相对应的两个数据系列添加到图表中。

```
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()
headings = ['Month', 'Product A', 'Product B']

data = [
   ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June'],
   [10, 40, 50, 20, 10, 50],
   [30, 60, 70, 50, 40, 30],
]

bold=wb.add_format({'bold':True})
worksheet.write_row('A1', headings, bold)
worksheet.write_column('A2', data[0])
worksheet.write_column('B2', data[1])
worksheet.write_column('C2', data[2])

chart1 = wb.add_chart({'type': 'line'})

chart1.add_series({
   'name': '=Sheet1!$B$1',
   'categories': '=Sheet1!$A$2:$A$7',
   'values': '=Sheet1!$B$2:$B$7',
})
chart1.add_series({
   'name': ['Sheet1', 0, 2],
   'categories': ['Sheet1', 1, 0, 6, 0],
   'values': ['Sheet1', 1, 2, 6, 2],
})
chart1.set_title ({'name': 'Sales analysis'})
chart1.set_x_axis({'name': 'Months'})
chart1.set_y_axis({'name': 'Units'})

worksheet.insert_chart('D2', chart1)

wb.close()

```

### 输出

执行上述程序后，XlsxWriter 生成折线图的方式如下：

![销售分析](img/330c93f240976b8325fdfd9880061667.png)

除了**data_labels**之外，**add_series()**方法还具有一个**标记**属性。这在折线图中特别有用。数据点由圆形、三角形、方形、菱形等标记符号表示。让我们为该图表中的两个数据系列分配**圆形**和**方形符号。**

```
chart1.add_series({
   'name': '=Sheet1!$B$1',
   'categories': '=Sheet1!$A$2:$A$7',
   'values': '=Sheet1!$B$2:$B$7',
   'data_labels': {'value': True},
   'marker': {'type': 'circle'},
})
chart1.add_series({
   'name': ['Sheet1', 0, 2],
   'categories': ['Sheet1', 1, 0, 6, 0],
   'values': ['Sheet1', 1, 2, 6, 2],
   'data_labels': {'value': True},
   'marker': {'type': 'square'},})

```

数据标签和标记将添加到折线图中。

![销售分析1](img/b8b4290890c911407cd942925cb0650e.png)

折线图还支持**stacked**和**percent_stacked**子类型。

![销售分析2](img/8488782861c7a93925d5c808e43cb07d.png)