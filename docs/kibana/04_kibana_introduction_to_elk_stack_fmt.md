# Kibana - Elk Stack 简介

Kibana 是一个开源可视化工具，主要用于分析折线图、条形图、饼图、热图等形式的大量日志。Kibana 与 Elasticsearch 和 Logstash 同步工作，共同构成所谓的 ELK 堆栈。

`ELK` 代表 Elasticsearch、Logstash 和 Kibana。`ELK` 是全球范围内用于日志分析的流行日志管理平台之一。

在 ELK 堆栈中 -

*   **Logstash** 从不同的输入源提取日志数据或其他事件。它处理事件，然后将其存储在 Elasticsearch 中。
*   **Kibana** 是一个可视化工具，它访问 Elasticsearch 的日志，并能够以折线图、条形图、饼图等形式显示给用户。

在本教程中，我们将与 Kibana 和 Elasticsearch 密切合作，并以不同的形式可视化数据。

在本章中，让我们了解如何一起使用 ELK 堆栈。此外，您还将看到如何 -

*   将 CSV 数据从 Logstash 加载到 Elasticsearch。
*   在 Kibana 中使用 Elasticsearch 的索引。

## 将 CSV 数据从 Logstash 加载到 Elasticsearch

我们将使用 CSV 数据通过 Logstash 将数据上传到 Elasticsearch。为了进行数据分析，我们可以从 `kaggle.com` 网站获取数据。`Kaggle.com` 网站上传了所有类型的数据，用户可以使用它来进行数据分析。

我们从这里获取了 `country.csv` 数据： [https://www.kaggle.com/fernandol/countries-of-the-world](https://www.kaggle.com/fernandol/countries-of-the-world)。您可以下载 csv 文件并使用它。

我们要使用的 csv 文件包含以下详细信息。

文件名 - `countriesdata.csv`

列 - "国家"、"地区"、"人口"、"面积"

您还可以创建一个虚拟 csv 文件并使用它。我们将使用 `logstash` 将这些数据从 `countriesdata.csv` 转储到 `elasticsearch`。

在终端中启动 `elasticsearch` 和 `Kibana` 并保持其运行。我们必须为 `logstash` 创建配置文件，其中包含有关 CSV 文件的列的详细信息以及其他详细信息，如下面给出的 `logstash` 配置文件所示 -

```
input {
   file {
      path => "C:/kibanaproject/countriesdata.csv"
      start_position => "beginning"
      sincedb_path => "NUL"
   }
}
filter {
   csv {
      separator => ","
      columns => ["Country","Region","Population","Area"]
   }
   mutate {convert => ["Population", "integer"]}
   mutate {convert => ["Area", "integer"]}
}
output {
   elasticsearch {
      hosts => ["localhost:9200"]
      index => "countriesdata-%{+dd.MM.YYYY}"
   }
   stdout {codec => json_lines }
}
```

在配置文件中，我们创建了 3 个组件 -

### 输入

我们需要指定输入文件的路径，在我们的例子中是 csv 文件。存储 csv 文件的路径被赋予 `path` 字段。

### 筛选

将使用带有分隔符的 `csv` 组件（在我们的示例中为逗号），以及可用于 csv 文件的列。由于 `logstash` 将所有数据视为字符串，因此如果我们希望将任何列用作整数，则必须使用上面所示的 `mutate` 指定浮点数。

### 输出

对于输出，我们需要指定需要放置数据的位置。在我们的例子中，我们使用的是 `elasticsearch`。需要提供给 `elasticsearch` 的数据是它运行的主机，我们将其称为 `localhost`。下一个字段是索引，我们将其命名为 "国家/地区-currentdate"。一旦 Elasticsearch 中的数据更新，我们就必须在 Kibana 中使用相同的索引。

将上述配置文件保存为 `logstash_countries.config`。请注意，我们需要在下一步中将此配置的路径提供给 `logstash` 命令。

要将数据从 csv 文件加载到 `elasticsearch`，我们需要启动 `elasticsearch` 服务器 -

![启动 Elasticsearch 服务器](img/034f843cb655a149d17cfdb46c9908ef.png)

现在，在浏览器中运行 `http://localhost:9200` 来确认 `elasticsearch` 是否运行成功。

![Elasticsearch 运行](img/b838b5a0183ed691ad4610cd5ca52382.png)

我们正在运行 `elasticsearch`。现在进入 `logstash` 安装路径并运行以下命令将数据上传到 `elasticsearch`。

```
> logstash -f logstash_countries.conf
```

![Elasticsearch 命令提示符](img/eca3259c1605626f40344da5aaf21a52.png)

![Elasticsearch上传数据](img/5f6ca85246bf49472304e312babfa50a.png)

上面的屏幕显示了从 CSV 文件加载到 Elasticsearch 的数据。要知道我们是否在 Elasticsearch 中创建了索引，我们可以按如下方式检查 -

我们可以看到创建的 `countriesdata-28.12.2018` 索引如上所示。

![国家数据索引](img/032aec01e42255fa122cd8fbbd64c392.png)

该指数的详细信息 - `countries-28.12.2018` 如下 -

![国家数据详细索引](img/8c82d525ec8ac395725456232564354c.png)

请注意，当数据从 `logstash` 上传到 `elasticsearch` 时，会创建带有属性的映射详细信息。

## 在 Kibana 中使用来自 Elasticsearch 的数据

目前，我们在 `localhost` 上运行 Kibana，端口 5601 - `http://localhost:5601`。Kibana 的 UI 如下所示 -

![Kibana跑步](img/3fc356d6291a573ac4589835fb22ac1e.png)

请注意，我们已经将 Kibana 连接到 Elasticsearch，并且我们应该能够在 Kibana 中看到 索引：`countries-28.12.2018`。

在 Kibana UI 中，单击左侧的“管理菜单”选项 -

![管理菜单](img/5f73d08713927f84ee760e428eab7e9e.png)

现在，单击索引管理 -

![指数管理](img/18e888e9756f6fd9620cedd411ba4236.png)

Elasticsearch 中存在的索引显示在索引管理中。我们将在 Kibana 中使用的索引是 `countriesdata-28.12.2018`。

因此，由于我们在 Kibana 中已经有了 Elasticsearch 索引，接下来将了解如何使用 Kibana 中的索引以饼图、条形图、折线图等形式可视化数据。