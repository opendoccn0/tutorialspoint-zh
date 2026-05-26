# Python Pandas - 日期功能

扩展时间序列，日期功能在金融数据分析中发挥着重要作用。在处理日期数据时，我们经常会遇到以下情况：

*   生成日期序列
*   将日期系列转换为不同的频率

## 创建日期范围

使用`date_range()`函数通过指定周期和频率，我们可以创建日期系列。默认情况下，范围的频率为天。

[现场演示](http://tpcg.io/74AmP0)

```python
import pandas as pd

print pd.date_range('1/1/2011', periods=5)
```

其输出如下：

```
DatetimeIndex(['2011-01-01', '2011-01-02', '2011-01-03', '2011-01-04', '2011-01-05'],
   dtype='datetime64[ns]', freq='D')
```

## 更改日期频率

[现场演示](http://tpcg.io/axPu73)

```python
import pandas as pd

print pd.date_range('1/1/2011', periods=5,freq='M')
```

其输出如下：

```
DatetimeIndex(['2011-01-31', '2011-02-28', '2011-03-31', '2011-04-30', '2011-05-31'],
   dtype='datetime64[ns]', freq='M')
```

## 日期范围

`bdate_range()`代表业务日期范围。与`date_range()`不同，它不包括星期六和星期日。

[现场演示](http://tpcg.io/0DNJwl)

```python
import pandas as pd

print pd.date_range('1/1/2011', periods=5)
```

其输出如下：

```
DatetimeIndex(['2011-01-01', '2011-01-02', '2011-01-03', '2011-01-04', '2011-01-05'],
   dtype='datetime64[ns]', freq='D')
```

观察一下，3 月 3 日之后，日期跳至 3 月 6 日，不包括 4 日和 5 日。只需检查日历中的日期即可。

`date_range`和`bdate_range`等便捷函数使用各种频率别名。`date_range`的默认频率是日历日，`bdate_range`的默认频率是工作日。

[现场演示](http://tpcg.io/W8n6Ol)

```python
import pandas as pd
start = pd.datetime(2011, 1, 1)
end = pd.datetime(2011, 1, 5)

print pd.date_range(start, end)
```

其输出如下：

```
DatetimeIndex(['2011-01-01', '2011-01-02', '2011-01-03', '2011-01-04', '2011-01-05'],
   dtype='datetime64[ns]', freq='D')
```

## 偏移别名

为有用的常见时间序列频率提供了许多字符串别名。我们将这些别名称为偏移别名。

| 别名 | 描述 | 别名 | 描述 |
| :--- | :--- | :--- | :--- |
| `B` | 工作日频率 | `BQS` | 业务季度开始频率 |
| `D` | 日历日频率 | `A` | 年（年）结束频率 |
| `W` | 每周频率 | `BA` | 业务年终频率 |
| `M` | 月末频率 | `BAS` | 营业年度开始频率 |
| `SM` | 半月结束频率 | `BH` | 营业时间频率 |
| `BM` | 营业月结束频率 | `H` | 每小时频率 |
| `MS` | 月份开始频率 | `T, min` | 每分钟频率 |
| `SMS` | 短信半月开始频率 | `S` | 其次频率 |
| `BMS` | 营业月开始频率 | `L, ms` | 毫秒 |
| `Q` | 季末频率 | `U, us` | 微秒 |
| `BQ` | 业务季末频率 | `N` | 纳秒 |
| `QS` | 季度开始频率 | | |