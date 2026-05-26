# Python XlsxWriter - 快速指南

# Python XlsxWriter - 概述

`XlsxWriter`是一个 Python 模块，用于创建使用开放 XML 标准的 Excel 2007 (XLSX) 格式的电子表格文件。`XlsxWriter`模块由 John McNamara 开发。其最早版本（0.0.1）于2013年发布。最新版本3.0.2于2021年11月发布。最新版本需要Python 3.4或以上版本。

## XlsxWriter 功能

`XlsxWriter`的一些重要功能包括 -

*   `XlsxWriter`创建的文件与 Excel XLSX 文件 100% 兼容。
*   `XlsxWriter`提供完整的格式化功能，例如合并单元格、定义名称、条件格式化等。
*   `XlsxWriter`允许以编程方式在 XLSX 文件中插入图表。
*   可以使用`XlsxWriter`设置自动过滤器。
*   `XlsxWriter`支持数据验证和下拉列表。
*   使用`XlsxWriter`，可以插入 PNG/JPEG/GIF/BMP/WMF/EMF 图像。
*   通过`XlsxWriter`，Excel 电子表格可以与 Pandas 库集成。
*   `XlsxWriter`还提供对添加宏的支持。
*   `XlsxWriter`具有用于写入大文件的内存优化模式。

# Python XlsxWriter - 环境设置

## 使用 PIP 安装 XlsxWriter

安装`XlsxWriter`最简单且推荐的方法是使用`PIP`安装程序。使用以下命令安装`XlsxWriter`（最好在虚拟环境中）。

```
pip3 install xlsxwriter
```

## 从 Tarball 安装

另一种选择是从其源代码安装`XlsxWriter`，托管在[https://github.com/jmcnamara/XlsxWriter/](https://github.com/jmcnamara/XlsxWriter/)。下载最新的源 tarball 并使用以下命令安装库 -

```
$ curl -O -L http://github.com/jmcnamara/XlsxWriter/archive/main.tar.gz
$ tar zxvf main.tar.gz
$ cd XlsxWriter-main/
$ python setup.py install
```

## 从 GitHub 克隆

您还可以克隆 GitHub 存储库并从中安装。

```
$ git clone https://github.com/jmcnamara/XlsxWriter.git
$ cd XlsxWriter
$ python setup.py install
```

要确认`XlsxWriter`是否已正确安装，请从 Python 提示符中检查其版本 -

```
>>> import xlsxwriter
>>> xlsxwriter.__version__
'3.0.2'
```

# Python XlsxWriter - 你好世界

## 入门

测试模块/库是否正常工作的第一个程序通常是编写 Hello world 消息。以下程序创建一个扩展名为 .XLSX 的文件。`xlsxwriter`模块中`Workbook`类的一个对象对应当前工作目录下的电子表格文件。

```
wb = xlsxwriter.Workbook('hello.xlsx')
```

接下来，调用`Workbook`对象的`add_worksheet()`方法在其中插入新工作表。

```
ws = wb.add_worksheet()
```

现在，我们可以通过调用工作表对象的`write()`方法在 A1 单元格中添加 Hello World 字符串。它需要两个参数：单元格地址和字符串。

```
ws.write('A1', 'Hello world')
```

## 例子

`hello.py`的完整代码如下：

```
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
ws.write('A1', 'Hello world')
wb.close()
```

## 输出

执行上述代码后，会在当前工作目录下创建`hello.xlsx`文件。您现在可以使用 Excel 软件打开它。

![你好世界](img/b86b9bf2eb8e4d32cda9cb2acc7766ba.png)

# Python XlsxWriter - 重要类

`XlsxWriter`库由以下类组成。这些类中定义的所有方法都允许以编程方式对 XLSX 文件执行不同的操作。课程是 -

*   `Workbook`类
*   `Worksheet`类
*   `Format`类
*   `Chart`类
*   `Chartsheet`类
*   `Exception`类

## Workbook 类

这是`XlsxWriter`模块公开的主类，也是您需要直接实例化的唯一类。它代表写入磁盘上的 Excel 文件。

```
wb=xlsxwriter.Workbook('filename.xlsx')
```

`Workbook`类定义了以下方法 -

| 先生编号 | 工作簿类别和说明 |
| :--- | :--- |
| 1 | `add_worksheet()`将新工作表添加到工作簿。 |
| 2 | `add_format()`用于创建新的`Format`对象，该对象用于将格式应用于单元格。 |
| 3 | `add_chart()`创建一个新的图表对象，可以通过`insert_chart()` `Worksheet`方法插入到工作表中 |
| 4 | `add_chartsheet()`将新图表表添加到工作簿。 |
| 5 | `close()`关闭`Workbook`对象并写入 XLSX 文件。 |
| 6 | `define_name()`在工作簿中创建定义的名称以用作变量。 |
| 7 | `add_vba_project()`用于使用二进制 VBA 项目文件将宏或函数添加到工作簿。 |
| 8 | `worksheets()`返回工作簿中的工作表列表。 |

## Worksheet 类

`Worksheet`类代表 Excel 工作表。此类的对象处理诸如将数据写入单元格或格式化工作表布局等操作。它是通过从`Workbook()`对象调用`add_worksheet()`方法创建的。

`Worksheet`对象可以访问以下方法 -

| 方法 | 描述 |
| :--- | :--- |
| `write()` | 将通用数据写入工作表单元格。**参数**- <br>*   `row` - 单元格行（零索引）。<br>*   `col` - 单元格列（零索引）。<br>*   `args` - 传递给子方法的附加参数，例如数字、字符串和`cell_format`。<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。 |
| `write_string()` | 将字符串写入由行和列指定的单元格。**参数**- <br>*   `row (int)` - 单元格行（零索引）。<br>*   `col (int)` - 单元格列（零索引）。<br>*   `string (string)` - 要写入单元格的字符串。<br>*   `cell_format (Format)` - 可选格式对象。<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。<br>*   `-2` - 字符串被截断为 32k 个字符。 |
| `write_number()` | 将数字类型写入由行和列指定的单元格。**参数**- <br>*   `row (int)` - 单元格行（零索引）。<br>*   `col (int)` - 单元格列（零索引）。<br>*   `number (number)` - 要写入单元格的数字。<br>*   `cell_format (Format)` - 可选格式对象。<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。 |
| `write_formula()` | 将公式或函数写入由行和列指定的单元格。**参数**- <br>*   `row (int)` - 单元格行（零索引）。<br>*   `col (int)` - 单元格列（零索引）。<br>*   `formula (string)` - 写入单元格的公式。<br>*   `cell_format (Format)` - 可选格式对象。<br>*   `value` - 可选结果。公式计算得出的值。<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。 |
| `insert_image()` | 用于将图像插入到工作表中。图像可以是 PNG、JPEG、GIF、BMP、WMF 或 EMF 格式。**参数**- <br>*   `row (int)` - 单元格行（零索引）。<br>*   `col (int)` - 单元格列（零索引）。<br>*   `filename` - 图像文件名（如果需要，带有路径）。<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。 |
| `insert_chart()` | 用于将图表插入工作表中。图表对象是通过`Workbook` `add_chart()`方法创建的。**参数**- <br>*   `row (int)` - 单元格行（零索引）。<br>*   `col (int)` - 单元格列（零索引）。<br>*   `chart` - 图表对象。 |
| `conditional_format()` | 用于根据用户定义的条件向单元格或单元格区域添加格式设置。**参数**- <br>*   `first_row (int)` - 范围的第一行。（全零索引）<br>*   `first_col (int)` - 范围的第一列。<br>*   `last_row (int)` - 范围的最后一行。<br>*   `last_col (int)` - 范围的最后一个列。<br>*   `options (dict)` - 条件格式选项。必须是包含描述条件格式的类型和样式的参数的字典<br>**返回**-<br>*   `0` - 成功<br>*   `-1` - 行或列超出工作表范围。<br>*   `-2` - 参数或选项不正确。 |
| `add_table()` | 用于将一系列单元格分组到 Excel 表格中。**参数**- <br>*   `first_row (int)` - 范围的第一行。（全零索引）<br>*   `first_col (int)` - 范围的第一列。<br>*   `last_row (int)` - 范围的最后一行。<br>*   `last_col (int)` - 范围的最后一个列。<br>*   `options (dict)` - 表格式选项。 |
| `autofilter()` | 在工作表中设置自动筛选区域。它将下拉列表添加到二维工作表数据范围的标题中。用户可以根据简单的标准过滤数据。**参数**- <br>*   `first_row (int)` - 范围的第一行。（全零索引）<br>*   `first_col (int)` - 范围的第一列。<br>*   `last_row (int)` - 范围的最后一行。<br>*   `last_col (int)` - 范围的最后一个列。 |

## Format 类

格式对象是通过调用工作簿`add_format()`方法创建的。该对象可用的方法和属性与字体、颜色、图案、边框、对齐方式和数字格式有关。

### 字体格式化方法和属性 -

| 方法名称 | 描述 | 属性 |
| :--- | :--- | :--- |
| `set_font_name()` | 字体类型 | `'font_name'` |
| `set_font_size()` | 字体大小 | `'font_size'` |
| `set_font_color()` | 字体颜色 | `'font_color'` |
| `set_bold()` | 大胆的 | `'bold'` |
| `set_italic()` | 斜体 | `'italic'` |
| `set_underline()` | 强调 | `'underline'` |
| `set_font_strikeout()` | 三振 | `'font_strikeout'` |
| `set_font_script()` | 上标/下标 | `'font_script'` |

### 对齐格式设置方法和属性

| 方法名称 | 描述 | 属性 |
| :--- | :--- | :--- |
| `set_align()` | 水平对齐 | `'align'` |
| `set_valign()` | 垂直对齐 | `'valign'` |
| `set_rotation()` | 回转 | `'rotation'` |
| `set_text_wrap()` | 文本换行 | `'text_wrap'` |
| `set_reading_order()` | 阅读顺序 | `'reading_order'` |
| `set_text_justlast()` | 最后证明合理 | `'text_justlast'` |
| `set_center_across()` | 中心横跨 | `'center_across'` |
| `set_indent()` | 缩进 | `'indent'` |
| `set_shrink()` | 缩小以适合 | `'shrink'` |

## Chart 类

图表对象是通过指定图表类型的`Workbook`对象的`add_chart()`方法创建的。

```
chart = workbook.add_chart({'type': 'column'})
```

通过调用`insert_chart()`方法将图表对象插入到`Worksheet`中。

```
worksheet.insert_chart('A7', chart)
```

`XlxsWriter`支持以下图表类型 -

*   `area` - 创建区域（实心线）样式图表。
*   `bar` - 创建条形样式（转置直方图）图表。
*   `column` - 创建柱形（直方图）图表。
*   `line` - 创建线条样式图表。
*   `pie` - 创建饼图样式图表。
*   `doughnut` - 创建甜甜圈样式图表。
*   `scatter` - 创建散点样式图表。
*   `stock` - 创建股票样式图表。
*   `radar` - 创建雷达样式图表。

`Chart`类定义了以下方法 -

| 方法 | 描述 |
| :--- | :--- |
| `add_series(options)` | 将数据系列添加到图表中。可以给出以下属性 - <br>*   `values`, `categories`<br>*   `name`<br>*   `line`, `border`<br>*   `fill`, `pattern`, `gradient`<br>*   `data_labels`, `points` |
| `set_xaxis(options)` | 设置图表 X 轴选项，包括 <br>*   `name`, `name_font`<br>*   `num_font`, `num_format`<br>*   `line`, `fill`, `pattern`, `gradient`<br>*   `min`, `max`<br>*   `position_axis`<br>*   `label_position`, `label_align`<br>*   `date_axis`, `text_axis`<br>*   `minor_unit_type`, `major_unit_type` |
| `set_yaxis(options)` | 设置图表 Y 轴选项，包括 - <br>*   `name`, `name_font`<br>*   `num_font`, `num_format`<br>*   `line`, `fill`, `pattern`, `gradient`<br>*   `min`, `max`<br>*   `position_axis`<br>*   `label_position`, `label_align`<br>*   `date_axis`, `text_axis`<br>*   `minor_unit_type`, `major_unit_type` |
| `set_size()` | 该方法用于设置图表的尺寸。可以通过设置`width`和`height`或设置`x_scale`和`y_scale`来修改图表的大小。 |
| `set_title(options)` | 设置图表标题选项。**参数**- <br>*   `options (dict)` - 图表大小选项的字典。<br>*   `name` - 设置图表的名称（标题）。名称显示在图表上方。<br>*   `name_font` - 设置图表标题的字体属性。<br>*   `overlay` - 允许标题覆盖在图表上。<br>*   `layout` - 以图表相对单位设置标题的 (x, y) 位置。 |
| `set_legend()` | 此方法使用以下属性格式化图表图例 - <br>*   `none`<br>*   `position`, `font`, `border`<br>*   `fill`, `pattern`, `gradient` |

## Chartsheet 类

XLSX 文件中的图表表是仅包含图表而不包含其他数据的工作表。通过从`Workbook`对象调用`add_chartsheet()`方法来创建新的`Chartsheet`对象 -

```
chartsheet = workbook.add_chartsheet()
```

`Chartsheet`类的一些功能与数据工作表的功能类似，例如选项卡选择、页眉、页脚、边距和打印属性。但是，其主要目的是显示单个图表，而普通数据工作表可以包含一个或多个嵌入图表。

`Chartsheet`数据必须出现在单独的工作表中。因此，它总是使用`set_chart()`方法与至少一个数据工作表一起创建。

```
chartsheet = workbook.add_chartsheet()
chart = workbook.add_chart({'type': 'column'})
chartsheet.set_chart(chart)
```

请记住，图表表只能包含一个图表。

## 例子

以下代码将数据系列写入名为`Sheet1`的工作表中，但打开一个新的图表工作表以根据`Sheet1`中的数据添加柱形图。

```
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()

cs = wb.add_chartsheet()
chart = wb.add_chart({'type': 'column'})

data = [
   [10, 20, 30, 40, 50],
   [20, 40, 60, 80, 100],
   [30, 60, 90, 120, 150],
]
worksheet.write_column('A1', data[0])
worksheet.write_column('B1', data[1])
worksheet.write_column('C1', data[2]) 

chart.add_series({'values': '=Sheet1!$A$1:$A$5'})
chart.add_series({'values': '=Sheet1!$B$1:$B$5'})
chart.add_series({'values': '=Sheet1!$C$1:$C$5'})

cs.set_chart(chart)
cs.activate()

wb.close()
```

## 输出

![图表表类](img/c98efd2c0b268c3185fc5f5868b8bcc1.png)

# 异常类

XlsxWriter 识别各种运行时错误或异常，可以使用 Python 的错误处理技术捕获这些错误或异常，从而避免 Excel 文件损坏。XlsxWriter 中的 `Exception` 类如下 -

| 先生编号 | 异常类和描述 |
| --- | --- |
| 1 | `XlsxWriter`异常`XlsxWriter`的基本异常。 |
| 2 | `Xlsx`文件错误所有文件相关错误的基本异常。 |
| 3 | `Xlsx`输入错误所有输入数据相关错误的基本异常。 |
| 4 | `文件创建错误`如果将 xlsx 文件写入磁盘或文件已在 Excel 中打开时出现文件权限错误或 IO 错误，则会发生此情况。 |
| 5 | `未定义图像大小`如果图像不包含高度或宽度信息，则使用`insert_image()`方法引发。在 `Workbook` `close()`期间引发异常。 |
| 6 | `不支持的图像格式`如果图像不是受支持的文件格式之一，则引发该错误：PNG、JPEG、GIF、BMP、WMF 或 EMF。 |
| 7 | `空图表系列`当将图表添加到没有数据系列的工作表时，会出现此异常。 |
| 8 | `无效的工作表名称`如果工作表名称太长或包含无效字符。 |
| 9 | `重复工作表名称`当工作表名称已存在时，会引发此异常。 |

## 文件创建错误异常

假设已使用 Excel 应用程序打开名为`hello.xlsx`的工作簿，则以下代码将引发`FileCreateError` -

```python
import xlsxwriter
workbook = xlsxwriter.Workbook('hello.xlsx')
worksheet = workbook.add_worksheet()
workbook.close()
```

当该程序运行时，错误消息显示如下 -

```
PermissionError: [Errno 13] Permission denied: 'hello.xlsx'
During handling of the above exception, another exception occurred:
Traceback (most recent call last):
   File "hello.py", line 4, in <module>
   workbook.close()
File "e:\xlsxenv\lib\site-packages\xlsxwriter\workbook.py", line 326, in close
   raise FileCreateError(e)
xlsxwriter.exceptions.FileCreateError: [Errno 13] Permission denied: 'hello.xlsx'
```

## 处理异常

我们可以使用Python的异常处理机制来达到这个目的。

```python
import xlsxwriter
try:
   workbook = xlsxwriter.Workbook('hello.xlsx')
   worksheet = workbook.add_worksheet()
   workbook.close()
except:
   print ("The file is already open")
```

现在将显示自定义错误消息。

```
(xlsxenv) E:\xlsxenv>python ex34.py
The file is already open
```

## 异常空图表系列

另一种情况是在图表中添加数据系列时引发异常。

```python
import xlsxwriter
workbook = xlsxwriter.Workbook('hello.xlsx')
worksheet = workbook.add_worksheet()
chart = workbook.add_chart({'type': 'column'})
worksheet.insert_chart('A7', chart)
workbook.close()
```

这会导致 `EmptyChartSeries` 异常 -

```
xlsxwriter.exceptions.EmptyChartSeries: Chart1 must contain at least one data series.
```

# Python XlsxWriter - 单元格符号和范围

工作簿中的每个工作表都是由大量单元格组成的网格，每个单元格可以存储一项数据 - 值或公式。网格中的每个单元格由其行号和列号标识。

在 Excel 的标准单元格寻址中，列由字母 A、B、C、…、Z、AA、AB 等标识，行从 1 开始编号。

每个单元格的地址都是字母数字的，其中字母部分对应于列，数字对应于行。例如，地址“C5”指向列“C”和行号“5”中的单元格。

![单元格符号1](img/1b7a2d5f5d93afcc3c436c08b884c186.png)

## 单元格符号

标准 Excel 使用列字母和从 1 开始的行的字母数字序列。XlsxWriter 支持标准 Excel 表示法（`A1`表示法）以及`行列`表示法，行和列均使用基于零的索引。

### 例子

在以下示例中，使用 Excel 的标准单元格地址将字符串“Hello world”写入 A1 单元格，而使用行列表示法将“Welcome to XLSXWriter”写入单元格 C5。

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
ws.write('A1', 'Hello world')           # A1 notation
ws.write(4,2,"Welcome to XLSXWriter")   # Row-column notation
wb.close()
```

### 输出

使用 Excel 软件打开`hello.xlsx`文件。

![单元格符号2](img/cf2686da6e7effb7ec6e1adac23fa2a8.png)

当以编程方式引用单元格时，编号的行列表示法特别有用。在以下代码中，列表列表中的数据必须写入工作表中的一系列单元格。这是通过两个嵌套循环实现的，外部循环代表行号，内部循环代表列号。

```python
data = [
   ['Name', 'Physics', 'Chemistry', 'Maths', 'Total'],
   ['Ravi', 60, 70, 80],
   ['Kiran', 65, 75, 85],
   ['Karishma', 55, 65, 75],
]
for row in range(len(data)):
   for col in range(len(data[row])):
      ws.write(row, col, data[row][col])
```

使用下面代码中使用的工作表对象的`write_row()`方法可以实现相同的结果 -

```python
for row in range(len(data)):
   ws.write_row(6+row,0, data[row])
```

工作表对象具有`add_table()`方法，该方法将数据写入范围并转换为 Excel 范围，在顶行显示自动筛选下拉箭头。

```python
ws.add_table('G6:J9', {'data': data, 'header_row':True})
```

### 例子

上述所有三个代码的输出可以通过以下代码验证并显示在下图中 -

```python
import xlsxwriter

wb = xlsxwriter.Workbook('ex1.xlsx')
ws = wb.add_worksheet()

data = [
   ['Name', 'Physics', 'Chemistry', 'Maths', 'Total'],
   ['Ravi', 60, 70, 80],
   ['Kiran', 65, 75, 85],
   ['Karishma', 55, 65, 75],
]
for row in range(len(data)):
   for col in range(len(data[row])):
      ws.write(row, col, data[row][col])

for row in range(len(data)):
   ws.write_row(6+row,0, data[row])

ws.add_table('G6:J9', {'data': data, 'header_row':False})

wb.close()
```

### 输出

执行上述程序并使用Excel软件打开`ex1.xlsx`。

![单元格符号3](img/f685b19d2e7e22f00dd7e82d41db15a8.png)

# Python XlsxWriter - 定义的名称

在Excel中，可以通过用户定义的名称来标识单元格、公式或单元格区域，这些名称可以用作变量，使公式的定义易于理解。这可以使用`Workbook` 类的`Define_name()`方法来实现。

在下面的代码片段中，我们有一系列由数字组成的单元格。该范围已被命名为标记。

```python
data=['marks',50,60,70, 'Total']
ws.write_row('A1', data)
wb.define_name('marks', '=Sheet1!$A$1:$E$1')
```

如果名称分配给单元格范围，则`Define_name()`方法的第二个参数是一个字符串，其中包含工作表名称，后跟“ `!` ”符号，然后是使用绝对寻址方案的单元格范围。在本例中，sheet1 中的范围`A1:E1`被命名为`标记`。

该名称可以在任何公式中使用。例如，我们计算由名称`marks`标识的范围内的数字总和。

```python
ws.write('F1', '=sum(marks)')
```

我们还可以在`write_formula()`方法中使用命名单元格。在以下代码中，此方法用于计算利率为`Defined_name`的金额的利息。

```python
ws.write('B5', 10)
wb.define_name('rate', '=sheet1!$B$5')

ws.write_row('A5', ['Rate', 10])

data=['Amount',1000, 2000, 3000]
ws.write_column('A6', data)
ws.write('B6', 'Interest')
for row in range(6,9):
   ws.write_formula(row, 1, '= rate*$A{}/100'.format(row+1))
```

我们还可以使用`write_array_formula()`方法代替上面代码中的循环 -

```python
ws.write_array_formula('D7:D9' , '{=rate/100*(A7:A9)}')
```

## 例子

使用`define_name()`方法的完整代码如下：

```python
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

运行上述程序并使用 Excel打开`ex2.xlsx`。

![示例2 Xlsx](img/7c62d3ceaa94160c6628ce553d23bfbd.png)

# Python XlsxWriter - 公式和函数

`Worksheet` 类提供了三种使用公式的方法。

*   `write_formula()`
*   `write_array_formula()`
*   `write_dynamic_array_formula()`

所有这些方法都用于将公式和函数分配给单元格。

## write_formula() 方法

`write_formula()`方法需要单元格的地址以及包含有效 Excel 公式的字符串。在公式字符串内，仅接受 A1 样式地址表示法。但是，单元格地址参数可以是标准 Excel 类型，也可以是从零开始的行数和列数表示法。

### 例子

在下面的示例中，各种语句使用`write_formula()`方法。第一个使用标准 Excel 符号来指定公式。第二条语句使用行号和列号来指定设置公式的目标单元格的地址。在第三个示例中，`IF()`函数被分配给 G2 单元。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data=[
   ['Name', 'Phy', 'Che', 'Maths', 'Total', 'percent', 'Result' ],
   ['Arvind', 50,60,70]
]
ws.write_row('A1', data[0])
ws.write_row('A2', data[1])
ws.write_formula('E2', '=B2+C2+D2')
ws.write_formula(1,5, '=E2*100/300')
ws.write_formula('G2', '=IF(F2>=50, "PASS","FAIL")')

wb.close()
```

### 输出

Excel 文件显示以下结果 -

![写出公式](img/66c701194345f77147d5d2933e84c12f.png)

## write_array_formula() 方法

`write_array_formula()`方法用于在一定范围内扩展公式。在 Excel 中，数组公式对一组值执行计算。它可能返回单个值或一系列值。

数组公式由公式周围的一对大括号表示 - `{=SUM(A1:B1*A2:B2)}`。该范围可以由范围中第一个和最后一个单元格的行号和列号（例如 0,0, 2,2）指定，也可以由字符串表示形式“A1:C2”指定。

### 例子

在以下示例中，E、F 和 G 列使用数组公式来计算 B2:D4 范围内标记的总计、百分比和结果。

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data=[
   ['Name', 'Phy', 'Che', 'Maths', 'Total', 'percent', 'Result'],
   ['Arvind', 50,60,70],
   ['Amar', 55,65,75],
   ['Asha', 75,85,80]
]

for row in range(len(data)):
   ws.write_row(row,0, data[row])

ws.write_array_formula('E2:E4', '{=B2:B4+C2:C4+D2:D4}')
ws.write_array_formula(1,5,3,5, '{=(E2:E4)*100/300}')
ws.write_array_formula('G2:G4', '{=IF((F2:F4)>=50, "PASS","FAIL")}')

wb.close()
```

### 输出

以下是使用 MS Excel 打开工作表时的显示方式 -

![编写数组公式](img/bdc2ea84935cffb394b1a67a219cea0e.png)

## `write_dynamic_array_data()` 方法

`write_dynamic_array_data()`方法将动态数组公式写入单元格区域。EXCEL 365版本中引入了动态数组的概念，并且引入了一些利用动态数组优势的新函数。这些功能是 -

| 先生编号 | 功能及说明 |
| --- | --- |
| 1 | **筛选**过滤数据并返回匹配记录 |
| 2 | **随机数组**生成随机数数组 |
| 3 | **顺序**生成连续数字的数组 |
| 4 | **种类**按列对范围进行排序 |
| 5 | **排序方式**按另一个范围或数组对范围进行排序 |
| 6 | **独特的**从列表或范围中提取唯一值 |
| 7 | **X查找**替代 VLOOKUP |
| 8 | **X比赛**替换 MATCH 函数 |

动态数组是返回值的范围，其大小可以根据结果而改变。例如，`FILTER()`等函数返回一个值数组，该数组的大小可能会根据过滤结果而变化。

### 例子

在下面的示例中，数据范围为 `A1:D17`。过滤功能使用该范围，标准范围是`C1:C17`，其中给出了产品名称。`FILTER()`函数会生成动态数组，因为满足条件的行数可能会发生变化。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = (
   ['Region', 'SalesRep', 'Product', 'Units'],
   ['East',   'Tom',      'Apple',    6380],
   ['West',   'Fred',     'Grape',    5619],
   ['North',  'Amy',      'Pear',     4565],
   ['South',  'Sal',      'Banana',   5323],
   ['East',   'Fritz',    'Apple',    4394],
   ['West',   'Sravan',   'Grape',    7195],
   ['North',  'Xi',       'Pear',     5231],
   ['South',  'Hector',   'Banana',   2427],
   ['East',   'Tom',      'Banana',   4213],
   ['West',   'Fred',     'Pear',     3239],
   ['North',  'Amy',      'Grape',    6520],
   ['South',  'Sal',      'Apple',    1310],
   ['East',   'Fritz',    'Banana',   6274],
   ['West',   'Sravan',   'Pear',     4894],
   ['North',  'Xi',       'Grape',    7580],
   ['South',  'Hector',   'Apple',    9814])
for row in range(len(data)):
   ws.write_row(row,0, data[row])

ws.write_dynamic_array_formula('F1', '=FILTER(A1:D17,C1:C17="Apple")')
wb.close()
```

### 输出

请注意，`write_dynamic_array_formula()`的公式字符串不需要包含大括号。**生成的 `hello.xlsx` 必须使用 Excel 365 应用程序打开。**

![写入动态数组数据](img/72b841569e53cc94583a032ed3f66dea.png)

## Python XlsxWriter - 日期和时间

在 Excel 中，日期存储为实数，以便可以在计算中使用。默认情况下，1900 年 1 月 1 日（称为纪元）被视为 1，因此 2022 年 1 月 28 日对应于 44589。同样，时间表示为数字的小数部分，即天的百分比。因此，2022 年 1 月 28 日 11 点对应于 44589.45833。

![日期格式](img/78c9666ec1064f596c978ade392bc3e6.png)

### `set_num_format()` 方法

由于 Excel 中的日期或时间与任何其他数字一样，因此要将数字显示为日期，您必须对其应用 Excel 数字格式。使用 Format 对象的`set_num_format()`方法并使用适当的格式。

以下代码片段显示“dd/mm/yy”格式的数字。

```python
num = 44589
format1 = wb.add_format()
format1.set_num_format('dd/mm/yy')
ws.write('B2', num, format1)
```

### `num_format` 参数

或者，可以将`add_format()`方法的`num_format`参数设置为所需的格式。

```python
format1 = wb.add_format({'num_format':'dd/mm/yy'})
ws.write('B2', num, format1)
```

### 例子

以下代码显示了各种日期格式的数字。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

num=44589
ws.write('A1', num)

format2 = wb.add_format({'num_format': 'dd/mm/yy'})
ws.write('A2', num, format2)

format3 = wb.add_format({'num_format': 'mm/dd/yy'})
ws.write('A3', num, format3)

format4 = wb.add_format({'num_format': 'd-m-yyyy'})
ws.write('A4', num, format4)

format5 = wb.add_format({'num_format': 'dd/mm/yy hh:mm'})
ws.write('A5', num, format5)

format6 = wb.add_format({'num_format': 'd mmm yyyy'})
ws.write('A6', num, format6)

format7 = wb.add_format({'num_format': 'mmm d yyyy hh:mm AM/PM'})
ws.write('A7', num, format7)

wb.close()
```

### 输出

Excel 软件中的工作表如下所示 -

![数字格式参数](img/b25edd8ef81d8102b499b9c1763a23a5.png)

### `write_datetime()` 和 `strptime()`

XlsxWriter 的 Worksheet 对象还具有`write_datetime()`方法，该方法在处理使用 Python 标准库的 `datetime` 模块获取的日期和时间对象时非常有用。

`strptime()`方法从根据给定格式解析的字符串中返回`datetime`对象。下面给出了一些用于格式化字符串的代码 -

| **`%a`** | 工作日缩写名称 | 周日、周一 |
| **`%A`** | 工作日的完整名称 | 星期天星期一 |
| **`%d`** | 以零填充小数表示的月份中的某一天 | 01, 02 |
| **`%-d`** | 十进制数形式的月份中的某一天 | 1, 2.. |
| **`%b`** | 月份名称缩写 | 一月、二月 |
| **`%m`** | 以零填充的十进制数表示的月份 | 01, 02 |
| **`%-m`** | 十进制数形式的月份 | 1, 2 |
| **`%B`** | 完整的月份名称 | 一月二月 |
| **`%y`** | 不带世纪的年份作为补零十进制数 | 99, 00 |
| **`%-y`** | 不带世纪的年份为十进制数 | 0, 99 |
| **`%Y`** | 年份（世纪）为十进制数 | 2022年、1999年 |
| **`%H`** | 小时（24 小时制），以零填充的十进制数 | 01, 23 |
| **`%-H`** | 十进制数形式的小时（24 小时制） | 1, 23 |
| **`%I`** | 小时（12 小时制），以零填充的十进制数 | 01, 12 |
| **`%-I`** | 十进制数形式的小时（12 小时制） | 1, 12 |
| **`%p`** | 区域设置的 AM 或 PM | 上午下午 |
| **`%M`** | 以零填充的十进制数形式的分钟 | 01, 59 |
| **`%-M`** | 以十进制表示的分钟 | 1, 59 |
| **`%S`** | 第二个以零填充的十进制数 | 01, 59 |
| **`%-S`** | 第二位十进制数 | 1, 59 |
| **`%c`** | 区域设置的适当日期和时间表示 | 2022 年 9 月 30 日星期一 07:06:05 |

`strptime()`方法的使用如下 -

```python
>>> from datetime import datetime
>>> dt="Thu February 3 2022 11:35:5"
>>> code="%a %B %d %Y %H:%M:%S"
>>> datetime.strptime(dt, code)
datetime.datetime(2022, 2, 3, 11, 35, 5)
```

现在可以使用`write_datetime()`方法将此`datetime`对象写入工作表中。

### 例子

在以下示例中，`datetime`对象以不同的格式编写。

```python
import xlsxwriter
from datetime import datetime
wb = xlsxwriter.Workbook('hello.xlsx')
worksheet = wb.add_worksheet()

dt="Thu February 3 2022 11:35:5"
code="%a %B %d %Y %H:%M:%S"
obj=datetime.strptime(dt, code)
date_formats = (
   'dd/mm/yy',
   'mm/dd/yy',
   'dd m yy',
   'd mm yy',
   'd mmm yy',
   'd mmmm yy',
   'd mmmm yyy',
   'd mmmm yyyy',
   'dd/mm/yy hh:mm',
   'dd/mm/yy hh:mm:ss',
   'dd/mm/yy hh:mm:ss.000',
   'hh:mm',
   'hh:mm:ss',
   'hh:mm:ss.000',
)
worksheet.write('A1', 'Formatted date')
worksheet.write('B1', 'Format')
row = 1

for fmt in date_formats:
   date_format = wb.add_format({'num_format': fmt, 'align': 'left'})
   worksheet.write_datetime(row, 0, obj, date_format)
   worksheet.write_string(row, 1, fmt)
   row += 1
wb.close()
```

### 输出

使用 Excel 打开时，工作表如下所示。

![日期时间和字符串时间](img/399c6639837111fdb313888b839d8a3c.png)

## Python XlsxWriter - 表格

在 MS Excel 中，表格是已分组为单个实体的一系列单元格。它可以从公式中引用，并具有通用的格式属性。可以在工作表中定义一些功能，例如列标题、自动筛选器、总行数、列公式。

### `add_table()` 方法

工作表方法`add_table()`用于将单元格区域添加为表格。

```python
worksheet.add_table(first_row, first_col, last_row, last_col, options)
```

这两种方法、标准“`A1`”或“`行/列`”表示法都可以指定范围。`add_table()`方法可以采用以下一个或多个可选参数。请注意，除了 `range` 参数外，其他参数都是可选的。如果未给出，则创建一个空表。

### 例子

**数据**

该参数可用于指定表格单元格中的数据。看下面的例子 -

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = [
   ['Namrata',  75, 65, 80],
   ['Ravi',     60, 70, 80],
   ['Kiran',    65, 75, 85],
   ['Karishma', 55, 65, 75],
]
ws.add_table("A1:D4", {'data':data})

wb.close()
```

### 输出

这是结果 -

![添加表](img/f9f946a9ab6be8b07b4e2ca3363e84fe.png)

### 标题行

该参数可用于打开或关闭表中的标题行。默认情况下它是打开的。标题行将包含默认标题，例如第 1 列、第 2 列等。您可以使用 `columns` 参数设置所需的标题。

### 列

#### 例子

该属性用于设置列标题。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = [
   ['Namrata',  75, 65, 80],
   ['Ravi',     60, 70, 80],
   ['Kiran',    65, 75, 85],
   ['Karishma', 55, 65, 75],
]

ws.add_table("A1:D4",
{'data':data,
   'columns': [
   {'header': 'Name'},
   {'header': 'physics'},
   {'header': 'Chemistry'},
   {'header': 'Maths'}]
})
wb.close()
```

#### 输出

标题行现在设置如下所示 -

![标题行](img/38bcc4f58fd2f9fda643f7a9ed2ae50a.png)

### 自动过滤器

默认情况下，此参数为 ON。设置为“关闭”时，标题行不显示用于设置过滤条件的下拉箭头。

### 姓名

在Excel工作表中，表格被命名为Table1、Table2等。`name`参数可以根据需要设置表格的名称。

```python
ws.add_table("A1:E4", {'data':data, 'name':'marklist'})
```

### 公式

可以通过在列选项中指定公式子属性来创建带有公式的列。

#### 例子

在以下示例中，表的名称属性设置为“marklist”。“总计”列 E 的公式执行分数求和，并分配公式子属性的值。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = [
   ['Namrata',  75, 65, 80],
   ['Ravi',     60, 70, 80],
   ['Kiran',    65, 75, 85],
   ['Karishma', 55, 65, 75],
]
formula = '=SUM(marklist[@[physics]:[Maths]])'
tbl = ws.add_table("A1:E5",
{'data': data,
   'autofilter': False,
   'name': 'marklist',
   'columns': [
      {'header': 'Name'},
      {'header': 'physics'},
      {'header': 'Chemistry'},
      {'header': 'Maths'},
      {'header': 'Total', 'formula': formula}
   ]
})
wb.close()
```

#### 输出

执行上述代码时，工作表将显示“**总计**”列以及分数总和。

![自动筛选](img/863baee85d629ab8b0dcd5470b3f8811.png)

## Python XlsxWriter - 应用过滤器

在 Excel 中，您可以使用逻辑表达式根据条件对表格数据设置过滤器。在 XlsxWriter 的工作表类中，我们有`autofilter()`方法或目的。此方法的强制参数是单元格范围。这将在标题行中创建下拉选择器。要应用一些标准，我们有两种可用的方法 - `filter_column()`或`filter_column_list()`。

## 对列应用过滤条件

在以下示例中，范围 `A1:D51`（即单元格 `0,0` 到 `50,3`）中的数据用作 `autofilter()` 方法的范围参数。使用 `filter_column()` 方法在第 `0` 列（带有区域标题）上设置过滤条件 `"Region == East"`。

### 例子

通过将工作表对象的 `set_row()` 方法的隐藏选项设置为 `true`，可以隐藏数据范围中不满足过滤条件的所有行。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = (
   ['Region', 'SalesRep', 'Product', 'Units'],
   ['East',   'Tom',      'Apple',    6380],
   ['West',   'Fred',     'Grape',    5619],
   ['North',  'Amy',      'Pear',     4565],
   ['South',  'Sal',      'Banana',   5323],
   ['East',   'Fritz',    'Apple',    4394],
   ['West',   'Sravan',   'Grape',    7195],
   ['North',  'Xi',       'Pear',     5231],
   ['South',  'Hector',   'Banana',   2427],
   ['East',   'Tom',      'Banana',   4213],
   ['West',   'Fred',     'Pear',     3239],
   ['North',  'Amy',      'Grape',    6520],
   ['South',  'Sal',      'Apple',    1310],
   ['East',   'Fritz',    'Banana',   6274],
   ['West',   'Sravan',   'Pear',     4894],
   ['North',  'Xi',       'Grape',    7580],
   ['South',  'Hector',   'Apple',    9814]
)
for row in range(len(data)):
   ws.write_row(row,0, data[row])

ws.autofilter(0, 0, 50, 3)

ws.filter_column(0, 'Region == East')

row = 1
for row_data in (data):
   region = row_data[0]

   if region != 'East':
      ws.set_row(row, options={'hidden': True})

   ws.write_row(row, 0, row_data)

   row += 1
wb.close()
```

### 输出

当我们借助 Excel 打开工作表时，我们会发现只有 `Region='East'` 的行是可见的，其他行是隐藏的（您可以通过清除过滤器来再次显示）。

![过滤标准1](img/6543785bf533ac60ecc431a30592a7b9.png)

列参数可以是零索引列号或字符串列名。Python 中允许的所有逻辑运算符都可以在条件中使用（`==`、`!=`、`<`、`>`、`<=`、`>=`）。可以在多个列上定义过滤条件，并且可以通过 `and` 或 `or` 运算符将它们组合起来。具有逻辑运算符的标准示例如下：

```python
ws.filter_column('A', 'x > 2000')
ws.filter_column('A', 'x != 2000')
ws.filter_column('A', 'x > 2000 and x<5000')
```

请注意，标准参数中的 `x` 只是一个正式的占位符，可以是任何合适的字符串，因为无论如何它在内部都会被忽略。

```python
ws.filter_column('A', 'price > 2000')
ws.filter_column('A', 'x != 2000')
ws.filter_column('A', 'marks > 60 and x<75')
```

XlsxWriter 还允许在包含字符串数据的列的过滤条件中使用通配符 `*` 和 `?`。

```python
ws.filter_column('A', 'name=K*') #starts with K
ws.filter_column('A', 'name=*K*') #contains K
ws.filter_column('A', 'name=?K*') # second character as K
ws.filter_column('A', 'name=*K??') #any two characters after K
```

### 例子

在以下示例中，A 列上的第一个过滤器要求区域为 West，D 列上的第二个过滤器的条件是 `units > 5000`。不满足条件 `region = West` 或 `units > 5000` 的行将被隐藏。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

data = (
   ['Region',  'SalesRep', 'Product', 'Units'],
   ['East',    'Tom',      'Apple',    6380],
   ['West',    'Fred',     'Grape',    5619],
   ['North',   'Amy',      'Pear',     4565],
   ['South',   'Sal',      'Banana',   5323],
   ['East',    'Fritz',    'Apple',    4394],
   ['West',    'Sravan',   'Grape',    7195],
   ['North',   'Xi',       'Pear',     5231],
   ['South',   'Hector',   'Banana',   2427],
   ['East',    'Tom',      'Banana',   4213],
   ['West',    'Fred',     'Pear',     3239],
   ['North',   'Amy',      'Grape',    6520],
   ['South',   'Sal',      'Apple',    1310],
   ['East',    'Fritz',    'Banana',   6274],
   ['West',    'Sravan',   'Pear',     4894],
   ['North',   'Xi',       'Grape',    7580],
   ['South',   'Hector',   'Apple',    9814])

for row in range(len(data)):
   ws.write_row(row,0, data[row])

ws.autofilter(0, 0, 50, 3)

ws.filter_column('A', 'x == West')
ws.filter_column('D', 'x > 5000')

row = 1
for row_data in (data[1:]):
   region = row_data[0]
   volume = int(row_data[3])

   if region == 'West' or volume > 5000:
      pass
   else:
      ws.set_row(row, options={'hidden': True})

   ws.write_row(row, 0, row_data)
   row += 1

wb.close()
```

### 输出

在 Excel 中，可以在 A 列和 D 列标题上看到筛选器图标。过滤后的数据如下所示：

![过滤标准2](img/7a2d89c07aaac48df67388092e1a0ac7.png)

## 应用列列表过滤器

`filter_column_list()` 方法可用于以 Excel 2007 样式表示具有多个选定条件的筛选器。

```python
ws.filter_column_list(col, list)
```

第二个参数是与给定列中的数据相匹配的值列表。例如：

```python
ws.filter_column_list('C', ['March', 'April', 'May'])
```

它会过滤数据，以便 C 列中的值与列表中的任何项目匹配。

### 例子

在以下示例中，`filter_column_list()` 方法用于过滤 `区域` 等于 East 或 West 的行。

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
data = (
   ['Region', 'SalesRep', 'Product', 'Units'],
   ['East',   'Tom',      'Apple',    6380],
   ['West',   'Fred',     'Grape',    5619],
   ['North',  'Amy',      'Pear',     4565],
   ['South',  'Sal',      'Banana',   5323],
   ['East',   'Fritz',    'Apple',    4394],
   ['West',   'Sravan',   'Grape',    7195],
   ['North',  'Xi',       'Pear',     5231],
   ['South',  'Hector',   'Banana',   2427],
   ['East',   'Tom',      'Banana',   4213],
   ['West',   'Fred',     'Pear',     3239],
   ['North',  'Amy',      'Grape',    6520],
   ['South',  'Sal',      'Apple',    1310],
   ['East',   'Fritz',    'Banana',   6274],
   ['West',   'Sravan',   'Pear',     4894],
   ['North',  'Xi',       'Grape',    7580],
   ['South',  'Hector',   'Apple',    9814]
)
for row in range(len(data)):
   ws.write_row(row,0, data[row])

ws.autofilter(0, 0, 50, 3)

l1= ['East', 'West']
ws.filter_column_list('A', l1)

row = 1
for row_data in (data[1:]):
   region = row_data[0]

   if region not in l1:
      ws.set_row(row, options={'hidden': True})

   ws.write_row(row, 0, row_data)
   row += 1

wb.close()
```

### 输出

A 列显示自动筛选已应用。所有 Region 为 East 或 West 的行都会显示，其余行则隐藏。

![列列表过滤器1](img/6eb71dccfe0d90f2612592c5fcde25a0.png)

在 Excel 软件中，单击“区域”标题中的过滤器选择器箭头，我们应该看到应用了等于“东部”或“西部”的区域过滤器。

![列列表过滤器2](img/74f25b0224f6b00bf7e465b8e94a3fc8.png)

# Python XlsxWriter - 字体和颜色

## 使用字体

要执行工作表单元格的格式化，我们需要在 `add_format()` 方法的帮助下使用 Format 对象，并使用其属性或格式化方法对其进行配置。

```python
f1 = workbook.add_format()
f1.set_bold(True)
# or
f2 = wb.add_format({'bold':True})
```

然后，该格式对象用作工作表的 `write()` 方法的参数。

```python
ws.write('B1', 'Hello World', f1)
```

### 例子

要使单元格中的文本变为粗体、下划线、斜体或删除线，我们可以使用这些属性或相应的方法。在以下示例中，文本 Hello World 是使用 set 方法编写的。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

for row in range(4):
   ws.write(row,0, "Hello World")

f1=wb.add_format()
f2=wb.add_format()
f3=wb.add_format()
f4=wb.add_format()

f1.set_bold(True)
ws.write('B1', '=A1', f1)

f2.set_italic(True)
ws.write('B2', '=A2', f2)

f3.set_underline(True)
ws.write('B3', '=A3', f3)

f4.set_font_strikeout(True)
ws.write('B4', '=A4', f4)

wb.close()
```

### 输出

这是结果：

![使用字体1](img/c2a3a070d467959da138b08f84705c8c.png)

### 例子

另一方面，我们可以使用 `font_color`、`font_name` 和 `font_size` 属性来格式化文本，如下例所示：

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

for row in range(4):
   ws.write(row,0, "Hello World")

f1=wb.add_format({'bold':True, 'font_color':'red'})
f2=wb.add_format({'italic':True,'font_name':'Arial'})
f3=wb.add_format({'font_size':20})
f4=wb.add_format({'font_color':'blue','font_size':14,'font_name':'Times New Roman'})

ws.write('B1', '=A1', f1)
ws.write('B2', '=A2', f2)
ws.write('B3', '=A3', f3)
ws.write('B4', '=A4', f4)

wb.close()
```

### 输出

可以通过使用 Excel 打开工作表来验证上述代码的输出：

![使用字体2](img/80b40a70c1f26d7973664cb5ef2d6a86.png)

## 文本对齐

XlsxWriter 的 `Format` 对象也可以使用对齐方法/属性创建。对齐属性可以有`左`、`右`、`中心`和`对齐`值。

### 例子

```python
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
for row in range(4):
   ws.write(row,0, "Hello World")
ws.set_column('B:B', 30)

f1=wb.add_format({'align':'left'})
f2=wb.add_format({'align':'right'})
f3=wb.add_format({'align':'center'})
f4=wb.add_format({'align':'justify'})
ws.write('B1', '=A1', f1)
ws.write('B2', '=A2', f2)
ws.write('B3', '=A3', f3)
ws.write('B4', 'Hello World', f4)

wb.close()
```

### 输出

以下输出显示具有不同对齐方式的文本“Hello World”。请注意，工作表对象的`set_column()`方法将 B 列的宽度设置为 30。

![文本对齐方式1](img/bc76fe7d01c88a43d8a156e974c34f7f.png)

### 例子

`Format` 对象还具有`valign`属性来控制单元格的垂直放置。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()

for row in range(4):
   ws.write(row,0, "Hello World")

ws.set_column('B:B', 30)

for row in range(4):
   ws.set_row(row, 40)
f1=wb.add_format({'valign':'top'})
f2=wb.add_format({'valign':'bottom'})
f3=wb.add_format({'align':'vcenter'})
f4=wb.add_format({'align':'vjustify'})

ws.write('B1', '=A1', f1)
ws.write('B2', '=A2', f2)
ws.write('B3', '=A3', f3)
ws.write('B4', '=A4', f4)

wb.close()
```

### 输出

在上面的代码中，使用 `set_row()` 方法将第 1 行到第 4 行的高度设置为 40。

![文本对齐2](img/db133b7a33914ffd377ba98e408a6e52.png)

## 单元格背景和前景色

`Format`对象的两个重要属性是`bg_color`和`fg_color`，用于设置单元格的背景和前景色。

### 例子

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
ws.set_column('B:B', 30)

f1=wb.add_format({'bg_color':'red', 'font_size':20})
f2=wb.add_format({'bg_color':'#0000FF', 'font_size':20})

ws.write('B1', 'Hello World', f1)
ws.write('B2', 'HELLO WORLD', f2)
wb.close()
```

### 输出

上面代码的结果如下所示 -

![单元格背景和前景色](img/f36613a67bb48d1da5896f7af98baef7.png)

## Python XlsxWriter - 数字格式

在 Excel 中，“设置单元格格式”菜单的“数字”选项卡中提供了数字数据的不同格式设置选项。

![设置单元格格式](img/ef5426f85be566e12cd3115a0eec19ba.png)

要使用 XlsxWriter 控制数字的格式，我们可以使用`set_num_format()`方法或定义`add_format()`方法的`num_format`属性。

```python
f1 = wb.add_format()
f1.set_num_format(FormatCode)
#or
f1 = wb.add_format({'num_format': FormatCode})
```

Excel 具有多种预定义的数字格式。它们可以在“数字”选项卡的自定义类别下找到，如上图所示。例如，带有两位小数和逗号分隔符的数字的格式代码为`#,##0.00`。

### 例子

在以下示例中，数字 1234.52 使用不同的格式代码进行格式化。

```python
import xlsxwriter

wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
ws.set_column('B:B', 30)

num=1234.52

num_formats = (
   '0.00',
   '#,##0.00',
   '0.00E+00',
   '##0.0E+0',
   '₹#,##0.00',
)
ws.write('A1', 'Formatted Number')
ws.write('B1', 'Format')

row = 1
for fmt in num_formats:
   format = wb.add_format({'num_format': fmt})
   ws.write_number(row, 0, num, format)
   ws.write_string(row, 1, fmt)
   row += 1
wb.close()
```

### 输出

格式化的数字以及使用的格式代码如下图所示 -

![格式化数字](img/a41ec2efcfc4e8ae05a2cfd54da9d248.png)

## Python XlsxWriter - 边框

本节介绍如何应用单元格边框以及文本框周围的边框并设置其外观格式。

### 使用单元格边框

`add_format()`方法中控制单元格边框外观的属性如下表所示 -

| 描述 | 属性 | 方法 |
| :--- | :--- | :--- |
| 单元格边框 | `border` | `set_border()` |
| 下边框 | `bottom` | `set_bottom()` |
| 顶部边框 | `top` | `set_top()` |
| 左边框 | `left` | `set_left()` |
| 右边框 | `right` | `set_right()` |
| 边框颜色 | `border_color` | `set_border_color()` |
| 底色 | `bottom_color` | `set_bottom_color()` |
| 顶部颜色 | `top_color` | `set_top_color()` |
| 左颜色 | `left_color` | `set_left_color()` |
| 右颜色 | `right_color` | `set_right_color()` |

请注意，对于`add_format()`方法的每个属性，都有一个以`set_propertyname()`方法开头的相应格式类方法。