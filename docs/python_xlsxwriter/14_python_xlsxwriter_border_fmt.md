# Python XlsxWriter - 边框

本节介绍如何应用单元格边框以及文本框周围的边框并设置其外观格式。

## 使用单元格边框

`add_format()`方法中控制单元格边框外观的属性如下表所示 -

| 描述 | 财产 | 方法 |
| --- | --- | --- |
| 单元格边框 | 'border' | `set_border()` |
| 下边框 | 'bottom' | `set_bottom()` |
| 顶部边框 | 'top' | `set_top()` |
| 左边框 | 'left' | `set_left()` |
| 右边框 | 'right' | `set_right()` |
| 边框颜色 | 'border_color' | `set_border_color()` |
| 底色 | 'bottom_color' | `set_bottom_color()` |
| 顶部颜色 | 'top_color' | `set_top_color()` |
| 左颜色 | 'left_color' | `set_left_color()` |
| 正确的颜色 | 'right_color' | `set_right_color()` |

请注意，对于`add_format()`方法的每个属性，都有一个以`set_propertyname()`方法开头的相应格式类方法。

例如，要设置单元格周围的边框，我们可以在`add_format()`方法中使用 `border` 属性，如下所示 -

```
f1= wb.add_format({ 'border':2})
```

也可以通过调用`set_border()`方法来完成相同的操作-

```
f1 = workbook.add_format()
f1.set_border(2)
```

各个边框元素可以通过属性或格式方法进行配置，如下所示 -

*   `set_bottom()`
*   `set_top()`
*   `set_left()`
*   `set_right()`

这些边框方法/属性具有与预定义样式相对应的整数值，如下表所示 -

| 指数 | 姓名 | 重量 | 风格 |
| --- | --- | --- | --- |
| 0 | 没有任何 | 0 |  |
| 1 | 连续的 | 1 | ------------ |
| 2 | 连续的 | 2 | ------------ |
| 3 | 短跑 | 1 | - - - - - - |
| 4 | 点 | 1 | 。。。。。。 |
| 5 | 连续的 | 3 | ------------ |
| 6 | 双倍的 | 3 | =========== |
| 7 | 连续的 | 0 | ------------ |
| 8 | 短跑 | 2 | - - - - - - |
| 9 | 点划线 | 1 | - . - . - . |
| 10 | 点划线 | 2 | - . - . - . |
| 11 | 点划线 点划线 | 1 | - . 。- . 。 |
| 12 | 点划线 点划线 | 2 | - . 。- . 。 |
| 13 | 斜线点 | 2 | / - . / - . |

### 例子

以下代码显示了如何使用 `border` 属性。这里，每行都有与连续粗体相对应的边框样式 2。

```
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

f1=wb.add_format({'bold':True, 'border':2, 'border_color':'red'})
f2=wb.add_format({'border':2, 'border_color':'red'})

headings = ['Month', 'Product A', 'Product B']

data = [
   ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June'],
   [10, 40, 50, 20, 10, 50],
   [30, 60, 70, 50, 40, 30],
]

ws.write_row('A1', headings, f1)
ws.write_column('A2', data[0], f2)
ws.write_column('B2', data[1],f2)
ws.write_column('C2', data[2],f2)

wb.close()
```

### 输出

工作表在单元格周围显示粗体边框。

![细胞边框](img/abb0821dcd6596834f40c6b58320b42b.png)

## 使用文本框边框

`border` 属性也可用于文本框对象。文本框也有与边框类似的线条属性，因此它们可以互换使用。边框本身可以进一步通过 `none`、`color`、`width` 和`dash_type`参数进行格式化。

`Line` 或 `border` 设置为 `none` 意味着文本框将没有任何边框。`dash_type`参数可以是以下任何值 -

*   `solid`
*   `round_dot`
*   `square_dot`
*   `dash`
*   `dash_dot`
*   `long_dash`
*   `long_dash_dot`
*   `long_dash_dot_dot`

### 例子

这是一个显示两个文本框的程序，其中一个带有实线边框，颜色为红色；第二个框有蓝色的`dash_dot`类型边框。

```
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

ws.insert_textbox('B2', 'Welcome to Tutorialspoint',
{'border': {'color': '#FF9900'}})

ws.insert_textbox('B10', 'Welcome to Tutorialspoint', {
   'line':
   {'color': 'blue', 'dash_type': 'dash_dot'}
})
wb.close()
```

### 输出

输出工作表显示文本框边框。

![文本框边框](img/bb310314e4d1bf28e683deb67dd667e9.png)