# Python XlsxWriter - 添加图表

Excel 最重要的功能之一是它能够将数据转换为图表。图表是数据的直观表示。可以从“图表”菜单生成不同类型的图表。

![插入图表](img/aea722d738b41a438bfe56b23fa0478c.png)

为了以编程方式生成图表，XlsxWriter 库有一个 `Chart` 类。它的对象是通过调用 `Workbook` 类的 `add_chart()` 方法获得的。然后借助 `add_series()` 方法将其与工作表中的数据范围关联起来。然后使用其 `insert_chart()` 方法将图表对象插入到工作表中。

## 例子：简单柱形图

下面给出的是显示简单柱形图的代码。

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()
chart = wb.add_chart({'type': 'column'})

data = [
   [10, 20, 30,  40,  50],
   [20, 40, 60,  80, 100],
   [30, 60, 90, 120, 150],
]
worksheet.write_column('A1', data[0])
worksheet.write_column('B1', data[1])
worksheet.write_column('C1', data[2])

chart.add_series({'values': '=Sheet1!$A$1:$A$5'})
chart.add_series({'values': '=Sheet1!$B$1:$B$5'})
chart.add_series({'values': '=Sheet1!$C$1:$C$5'})

worksheet.insert_chart('B7', chart)

wb.close()
```

## 输出

生成的图表嵌入在工作表中，如下所示 -

![添加系列](img/a014b4eb2e8f118073918caee0f4a39b.png)

`add_series()` 方法具有以下附加参数 -

*   `values` - 这是最重要的属性强制选项。它将图表与其显示的工作表数据链接起来。
*   `categories` - 设置图表类别标签。如果未给出，图表将仅假定从 1…n 的连续序列。
*   `name` - 设置系列的名称。该名称显示在公式栏中。
*   `line` - 设置系列线类型的属性，例如颜色和宽度。
*   `border` - 设置系列的边框属性，例如颜色和样式。
*   `fill` - 设置系列的纯色填充属性，例如颜色。
*   `pattern` - 设置系列的图案填充属性。
*   `gradient` - 设置系列的渐变填充属性。
*   `data_labels` - 设置系列的数据标签。
*   `points` - 设置系列中各个点的属性。

## 例子：定义值和类别

在以下示例中，在添加数据系列时，定义了值和类别属性。该示例的数据是 -

```python
# Add the worksheet data that the charts will refer to.
headings = ['Name', 'Phy', 'Maths']
data = [
   ["Jay",   30, 60],
   ["Mohan", 40, 50],
   ["Veeru", 60, 70],
]
```

创建图表对象后，第一个数据系列对应于 name 属性值为 phy 的列。第一列中学生的姓名用作类别

```python
chart1.add_series({
   'name': '=Sheet1!$B$1',
   'categories': '=Sheet1!$A$2:$A$4',
   'values': '=Sheet1!$B$2:$B$4',
})
```

第二个数据系列也将 A 列中的名称引用为类别，将标题为 Maths 的 C 列中的名称引用为值属性。

```python
chart1.add_series({
   'name': ['Sheet1', 0, 2],
   'categories': ['Sheet1', 1, 0, 3, 0],
   'values': ['Sheet1', 1, 2, 3, 2],
})
```

## 例子：完整示例代码

这是完整的示例代码 -

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()
chart1 = wb.add_chart({'type': 'column'})

# Add the worksheet data that the charts will refer to.
headings = ['Name', 'Phy', 'Maths']
data = [
   ["Jay",   30, 60],
   ["Mohan", 40, 50],
   ["Veeru", 60, 70],
]

worksheet.write_row(0,0, headings)
worksheet.write_row(1,0, data[0])
worksheet.write_row(2,0, data[1])
worksheet.write_row(3,0, data[2])

chart1.add_series({
   'name': '=Sheet1!$B$1',
   'categories': '=Sheet1!$A$2:$A$4',
   'values': '=Sheet1!$B$2:$B$4',
})

chart1.add_series({
   'name': ['Sheet1', 0, 2],
   'categories': ['Sheet1', 1, 0, 3, 0],
   'values': ['Sheet1', 1, 2, 3, 2],
})

worksheet.insert_chart('B7', chart1)

wb.close()
```

## 输出

工作表和基于它的图表如下所示 -

![添加系列1](img/8e34750617192ebd7b46779282aa2fba.png)

`add_series()` 方法还具有 `data_labels` 属性。如果设置为 `True`，则绘制的数据点的值将显示在每列的顶部。

## 例子：显示数据标签

这是 `add_series()` 方法的完整代码示例 -

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()
chart1 = wb.add_chart({'type': 'column'})

# Add the worksheet data that the charts will refer to.
headings = ['Name', 'Phy', 'Maths']
data = [
   ["Jay",   30, 60],
   ["Mohan", 40, 50],
   ["Veeru", 60, 70],
]

worksheet.write_row(0,0, headings)
worksheet.write_row(1,0, data[0])
worksheet.write_row(2,0, data[1])
worksheet.write_row(3,0, data[2])

chart1.add_series({
   'name': '=Sheet1!$B$1',
   'categories': '=Sheet1!$A$2:$A$4',
   'values': '=Sheet1!$B$2:$B$4',
   'data_labels': {'value':True},
})
chart1.add_series({
   'name': ['Sheet1', 0, 2],
   'categories': ['Sheet1', 1, 0, 3, 0],
   'values': ['Sheet1', 1, 2, 3, 2],
   'data_labels': {'value':True},
})
worksheet.insert_chart('B7', chart1)

wb.close()
```

## 输出

执行代码并打开 `Hello.xlsx`。柱形图现在显示数据标签。

![你好Xlsx](img/fa9175a2ad22e21caebd56d5aa7fa922.png)

可以为所有类型的图表显示数据标签。数据标签的位置参数可以设置为顶部、底部、左侧或右侧。

XlsxWriter 支持以下类型的图表 -

*   `area` - 创建区域（实心线）样式图表。
*   `bar` - 创建条形图样式（转置直方图）图表。
*   `column` - 创建柱形（直方图）图表。
*   `line` - 创建线条样式图表。
*   `pie` - 创建饼图样式图表。
*   `doughnut` - 创建甜甜圈样式图表。
*   `scatter` - 创建散点样式图表。
*   `stock` - 创建股票样式图表。
*   `radar` - 创建雷达样式图表。

许多图表类型也有子类型。例如，柱形图、条形图、面积图和折线图的子类型为 `stacked` 和 `percent_stacked`。类型和子类型参数可以在 `add_chart()` 方法中给出。

```python
workbook.add_chart({'type': column, 'subtype': 'stacked'})
```

该图表通过其 `insert_chart()` 方法嵌入到工作表中，该方法采用以下参数 -

```python
worksheet.insert_chart(location, chartObj, options)
```

`options` 参数是一个字典，用于配置图表的位置和比例。选项属性及其默认值是 -

```python
{
   'x_offset':        0,
   'y_offset':        0,
   'x_scale':         1,
   'y_scale':         1,
   'object_position': 1,
   'description':     None,
   'decorative':      False,
}
```

`x_offset` 和 `y_offset` 值以像素为单位，而 `x_scale` 和 `y_scale` 值用于水平/垂直缩放图表。`description` 字段可用于指定图表的描述或“替代文本”字符串。

`decorative` 参数用于将图表标记为装饰性的，因此对于自动屏幕阅读器来说不提供任何信息。它必须设置为 `True`/`False`。最后，`object_position` 参数控制图表的对象定位。它允许以下值 -

*   `1` - 使用单元格移动和调整大小（默认）。
*   `2` - 移动但不调整单元格大小。
*   `3` - 不要移动细胞或调整细胞大小。