# Elasticsearch - 日志 UI

Kibana 还可以帮助可视化各种来源的日志数据。日志是基础设施运行状况、性能需求和安全漏洞分析等的重要分析来源。Kibana 可以连接到各种日志，如 Web 服务器日志、`Elasticsearch` 日志和 `CloudWatch` 日志等。

## Logstash 日志

在 `Kibana` 中，我们可以连接 `logstash` 日志进行可视化。首先，我们从 `Kibana` 主屏幕中选择“日志”按钮，如下所示 -

![Logstash 日志](img/629da8e6ab2b8bfae720aa19029b7ae5.png)

然后我们选择“更改源配置”选项，这使我们可以选择 `Logstash` 作为源。下面的屏幕还显示了我们作为日志源的其他类型的选项。

![更改源配置](img/47b261b8de022d1337ab2e9a6e06f0ba.png)

您可以流式传输数据以进行实时日志尾随，也可以暂停流式传输以关注历史日志数据。当您流式传输日志时，最新的日志将显示在控制台底部。

如需进一步参考，您可以参考我们的 [`Logstash`](/logstash/index.htm) 教程。