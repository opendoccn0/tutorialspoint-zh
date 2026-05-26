# Python Pandas - 选项和自定义

Pandas 提供 API 来定制其行为的某些方面，其中最常用的是显示。

API 由五个相关函数组成。他们是：

*   `get_option()`
*   `set_option()`
*   `reset_option()`
*   `describe_option()`
*   `option_context()`

现在让我们了解这些功能是如何运作的。

## get_option(参数)

`get_option` 采用单个参数并返回以下输出中给出的值。

### display.max_rows

显示默认值的数量。解释器读取该值并显示以该值作为显示上限的行。

[*现场演示*](http://tpcg.io/qSakiE)

```python
import pandas as pd
print(pd.get_option("display.max_rows"))
```

其**输出**如下：

```text

```

### display.max_columns

显示默认值的数量。解释器读取该值并显示以该值作为显示上限的行。

[*现场演示*](http://tpcg.io/n8cWY1)

```python
import pandas as pd
print(pd.get_option("display.max_columns"))
```

其**输出**如下：

```text

```

这里，60和20是默认配置参数值。

## set_option(参数, 值)

`set_option` 接受两个参数并将值设置为参数，如下所示。

### display.max_rows

使用 `set_option()`，我们可以更改要显示的默认行数。

[*现场演示*](http://tpcg.io/78Xxx6)

```python
import pandas as pd

pd.set_option("display.max_rows", 80)

print(pd.get_option("display.max_rows"))
```

其**输出**如下：

```text

```

### display.max_columns

使用 `set_option()`，我们可以更改要显示的默认行数。

[*现场演示*](http://tpcg.io/zL607v)

```python
import pandas as pd

pd.set_option("display.max_columns", 30)

print(pd.get_option("display.max_columns"))
```

其**输出**如下：

```text

```

## reset_option(参数)

`reset_option` 接受一个参数并将值设置回默认值。

### display.max_rows

使用 `reset_option()`，我们可以将值更改回要显示的默认行数。

[*现场演示*](http://tpcg.io/O7iNzM)

```python
import pandas as pd

pd.reset_option("display.max_rows")
print(pd.get_option("display.max_rows"))
```

其**输出**如下：

```text

```

## describe_option(参数)

`describe_option` 打印参数的描述。

### display.max_rows

使用 `reset_option()`，我们可以将值更改回要显示的默认行数。

[*现场演示*](http://tpcg.io/ljqd0X)

```python
import pandas as pd
pd.describe_option("display.max_rows")
```

其**输出**如下：

```text
display.max_rows : int
   If max_rows is exceeded, switch to truncate view. Depending on
   'large_repr', objects are either centrally truncated or printed as
   a summary view. 'None' value means unlimited.

   In case python/IPython is running in a terminal and `large_repr`
   equals 'truncate' this can be set to 0 and pandas will auto-detect
   the height of the terminal and print a truncated object which fits
   the screen height. The IPython notebook, IPython qtconsole, or
   IDLE do not run in a terminal and hence it is not possible to do
   correct auto-detection.
   [default: 60] [currently: 60]
```

## option_context()

`option_context` 上下文管理器用于临时设置 `with` 语句中的选项。当您退出 `with` 块时，选项值会自动恢复。

### display.max_rows

使用 `option_context()`，我们可以临时设置该值。

[*现场演示*](http://tpcg.io/GNSCEU)

```python
import pandas as pd
with pd.option_context("display.max_rows", 10):
   print(pd.get_option("display.max_rows"))
   print(pd.get_option("display.max_rows"))
```

其**输出**如下：

```text

```

看看第一个和第二个打印语句之间的区别。第一条语句打印 `option_context()` 设置的值，该值在 `with` 上下文本身中是临时的。在 `with` context 之后，第二个 print 语句打印配置的值。

### 常用参数

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `display.max_rows` 显示要显示的最大行数 |
| 2 | `display.max_columns` 显示要显示的最大列数 |
| 3 | `display.expand_frame_repr` 显示数据框以拉伸页面 |
| 4 | `display.max_colwidth` 显示最大列宽 |
| 5 | `display.precision` 显示十进制数的精度 |