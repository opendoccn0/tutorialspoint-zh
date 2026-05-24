# QlikView - 间隔匹配

* * *

QlikView IntervalMatch 是一个强大的函数，用于将不同的数值与数字间隔进行匹配。它对于分析事件实际发生情况与计划事件的情况非常有用。使用场景的示例是在生产车间的装配线上，皮带计划在特定时间和特定持续时间内运行。然而，由于故障等原因，实际运行可能会在不同的时间点发生。

## 例子

考虑一条装配线，其中有三个传送带，分别为 A、B 和 C。它们计划在一天的特定时间启动和停止。在某一天，我们研究实际的开始和结束时间并分析当天发生的所有事情。为此，我们考虑如下所示的两组观察结果。

```
# Data Set for AssembilyLine.
StartTime,EndTime, BeltNo
00:05,4:20, A
1:50,2:45,B
3:15,10:30,C

# Data set for the events happened.
ActualTime,Product
1:10,Start Belt A
2:24,Stop Belt A
3:25,Restart Belt A
4:35,Stop Belt A
2:20,Start Belt B
3:11, Stop Belt B
3:15,Start Belt C
11:20, Stop Belt C

```

### 创建脚本

**我们使用Control+E**在新的 QlikView 文档中打开脚本编辑器。以下代码创建所需的表作为内联数据。创建此脚本后，按**Control+R**将数据重新加载到 QlikView 文档中。

![间隔匹配_创建_表](img/228c11a1b7244cfa005176fd72ea5596.png)

### 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示 IntervalMatch 函数生成的数据。转到菜单项**“布局”→“新建工作表对象”→“表格框”**。将出现以下窗口，其中我们提到表的标题并选择要显示的所需字段。

![间隔匹配_创建_表](img/87c2358dab73a133e42787ddeb515173.png)

### 显示表格框

单击上述窗口中的“确定”后，会出现一个表格，其中显示与间隔“开始时间”和“结束时间”相匹配的“实际时间”字段。

![间隔匹配表数据](img/034d64cb96565a85f200d7cdb753f198.png)