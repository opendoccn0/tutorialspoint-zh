# Kibana - 泰美狮

Timelion，也称为时间线，是另一种可视化工具，主要用于基于时间的数据分析。要使用时间轴，我们需要使用简单的表达式语言，它将帮助我们连接到索引并对数据执行计算以获得我们需要的结果。

## 我们可以在哪里使用Timelion？

当您想要比较时间相关数据时，可以使用 Timelion。例如，您有一个网站，每天都会收到您的浏览量。您想要分析数据，将当前周的数据与上周的数据进行比较，即周一至周一、周二至周二等，了解浏览量和流量的差异。

## 开始使用 Timelion

要开始使用 Timelion，请单击 Timelion，如下所示 -

![始于泰美狮](img/fb45a76da5063de6bae507bab37bf467.png)

Timelion 默认显示所有索引的时间线，如下所示 -

![泰联指数](img/6e7686364fee31c5092da08e0d768974.png)

Timelion 使用表达式语法。

**注意**- `es(*)` => 表示所有索引。

要获取可与 Timelion 一起使用的功能的详细信息，只需单击文本区域，如下所示 -

![单击文本区域](img/9421c2301b7ad23ea6948c78957725f7.png)

它为您提供了与表达式语法一起使用的函数列表。

启动 Timelion 后，它会显示一条欢迎消息，如下所示。突出显示的部分（即跳转到函数参考）给出了可与 timelion 一起使用的所有函数的详细信息。

## 天狮欢迎辞

Timelion欢迎信息如下所示 -

![欢迎留言](img/f19c70dd1822cf365ad45e725cd32278.png)

单击下一步按钮，它将引导您了解其基本功能和用法。现在，当您单击“下一步”时，您可以看到以下详细信息 -

![天狮基本功能](img/0bda8e12ed42c2061c7cefd0025b79a1.png)

![查询Elasticsearch数据源](img/bf49b3a1a7c02b4b30c993ed0dc9a56a.png)

![表达Elasticsearch数据源](img/8a5844f2ecdd848d50b7da42a596ab1d.png)

![转换数据](img/5216deb27c1fa38ff5f4da567297a8c9.png)

## Timelion函数参考

单击“帮助”按钮获取 Timelion 可用的函数参考的详细信息 -

![功能参考](img/1cb057a0b7b397e23c64c93272cae03c.png)

## 泰联配置

timelion 的设置在 Kibana Management → Advanced Settings 中完成。

![泰联配置](img/a5f8f23895cdd57d41376160b5424aa3.png)

单击高级设置并从类别中选择 Timelion

![泰狮类别](img/34b26191d0b73e49fd80793bee13e1ff.png)

选择 Timelion 后，它将显示 timelion 配置所需的所有必要字段。

![泰联必填字段](img/af49b8f051a876da97bfe670cf78cd7a.png)

在以下字段中，您可以更改默认索引和索引上使用的时间字段 -

![泰美联时间场](img/45cdca1946091687e20843737c0937d5.png)

默认为`_all`，时间字段为`@timestamp`。我们将保持原样，并更改 timelion 本身中的索引和时间字段。

## 使用 Timelion 可视化数据

我们将使用索引：`medicalvisits-26.01.2019`。以下是timelion 2017年1月1日至2017年12月31日显示的数据 -

![天狮展示](img/8c5713fc7b3a5579ad6d21f7ab6b4303.png)

用于上述可视化的表达式如下 -

```
.es(index=medicalvisits-26.01.2019,timefield=Visiting_Date).bars()
```

我们使用了索引`medicalvisits-26.01.2019`，该索引的时间字段是`Visiting_Date`，并使用了`bars()`函数。

下面我们按天分析了 2 个城市 2017 年 1 月的数据。

![泰联分析](img/5ab4934ea94aca67432c4b4fbeca137d.png)

使用的表达式是 -

```
.es(index=medicalvisits-26.01.2019,timefield=Visiting_Date, 
q=City:Sabadell).label(Sabadell),.es(index=medicalvisits-26.01.2019,
timefield=Visiting_Date, q=City:Terrassa).label(Terrassa)
```

此处显示了 2 天的时间线比较 -

### 表达

```
.es(index=medicalvisits-26.01.2019,timefield=Visiting_Date).label("August 2nd 2018"),
.es(index=medicalvisits-26.01.2019,timefield=Visiting_Date,offset=-1d).label("August 1st 2018")
```

这里我们使用了偏移量并给出了 1 天的差异。我们选择当前日期为2018年8月2日。因此它给出了2018年8月2日和2018年8月1日的数据差异。

![泰联比较](img/d724b6e87fd5610eab08db42b797e37e.png)

2017年1月前5名城市数据列表如下。我们在这里使用的表达式如下 -

```
.es(index=medicalvisits-26.01.2019,timefield=Visiting_Date,split=City.keyword:5)
```

![顶级城市列表](img/f3ae0065d7c3ae41850398850b6aca6b.png)

我们使用`split`并将字段名称指定为`City`，因为我们需要索引中的前五个城市，所以我们将其指定为`split=City.keyword:5`

它给出了每个城市的计数并列出了它们的名称，如绘制的图表所示。