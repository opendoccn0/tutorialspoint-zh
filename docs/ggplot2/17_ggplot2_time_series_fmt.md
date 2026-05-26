# ggplot2 - 时间序列

时间序列是表示按特定时间顺序排列的一系列数据点的图形。时间序列是在连续的等间隔时间点处的序列所得到的序列。时间序列可以被视为离散时间数据。我们将在本章中使用的数据集是“经济”数据集，其中包括美国经济时间序列的所有详细信息。

数据框包括以下属性：

| 日期 | 数据收集月份 |
| 普萨维特 | 个人储蓄率 |
| 聚氯乙烯 | 个人消费支出 |
| 失业 | 失业人数（千） |
| 不受阻碍 | 失业持续时间中位数 |
| 流行音乐 | 总人口（千） |

加载所需的包并设置默认主题以创建时间序列。

```r
> library(ggplot2)
> theme_set(theme_minimal())
> # Demo dataset
> head(economics)
# A tibble: 6 x 6
date           pce            pop          psavert       uempmed       unemploy
<date>         <dbl>         <dbl>         <dbl>         <dbl>         <dbl>
1 1967-07-01    507\.          198712        12.6          4.5           2944
2 1967-08-01    510\.          198911        12.6          4.7           2945
3 1967-09-01    516\.          199113        11.9          4.6           2958
4 1967-10-01    512\.          199311        12.9          4.9           3143
5 1967-11-01    517\.          199498        12.8          4.7           3066
6 1967-12-01    525\.          199657        11.8          4.8           3018
```

创建一个基本线图，以创建时间序列结构。

```r
> # Basic line plot
> ggplot(data = economics, aes(x = date, y = pop))+
+ geom_line(color = "#00AFBB", size = 2)
```

![时间序列结构](img/9b711188788a8789a49fc8a1594fa635.png)

我们可以使用以下命令绘制数据子集。

```r
> # Plot a subset of the data
> ss <- subset(economics, date > as.Date("2006-1-1"))
> ggplot(data = ss, aes(x = date, y = pop)) +
+ geom_line(color = "#FC4E07", size = 2)
```

![数据子集](img/d196d814c5629ef44251c93d84fd341b.png)

## 创建时间序列

在这里，我们将按日期绘制变量 `psavert` 和 `uempmed`。这里我们必须使用 `tidyr` 包重塑数据。这可以通过折叠同一列（新列）中的 `psavert` 和 `uempmed` 值来实现。R 函数：`gather()`[`tidyr`]。下一步涉及创建一个分组变量，其级别 = `psavert` 和 `uempmed`。

```r
> library(tidyr)
> library(dplyr)
Attaching package: ‘dplyr’
The following object is masked from ‘package:ggplot2’: vars
The following objects are masked from ‘package:stats’: filter, lag
The following objects are masked from ‘package:base’: intersect, setdiff, setequal, union
> df <- economics %>%
+    select(date, psavert, uempmed) %>%
+    gather(key = "variable", value = "value", -date)
> head(df, 3)
# A tibble: 3 x 3
date          variable     value
<date> <chr>   <dbl>
1 1967-07-01   psavert       12.6
2 1967-08-01   psavert       12.6
3 1967-09-01   psavert       11.9
```

使用以下命令创建多线图来查看“psavert”和“unempmed”之间的关系。

```r
> ggplot(df, aes(x = date, y = value)) +
+    geom_line(aes(color = variable), size = 1) +
+    scale_color_manual(values = c("#00AFBB", "#E7B800")) +
+    theme_minimal()
```

![多线图](img/5278aa5baf0a4137fd1fb4c911b8dbe0.png)