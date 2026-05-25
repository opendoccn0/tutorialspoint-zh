# Apache Flink - 运行 Flink 程序

* * *

在本章中，我们将学习如何运行 Flink 程序。

让我们在 Flink 集群上运行 Flink wordcount 示例。

转到 Flink 的主目录并在终端中运行以下命令。

```
bin/flink run examples/batch/WordCount.jar -input README.txt -output /home/ubuntu/flink-1.7.1/output.txt

```

![Flink 主目录](img/8a31f9e9901be6fbb41c397ac01533bd.png)

转到 Flink 仪表板，您将能够看到已完成的作业及其详细信息。

![Flink 仪表板](img/6eb36e2e75e45142150f34e24e4becd4.png)

如果您单击已完成的作业，您将获得作业的详细概述。

![单击已完成的作业](img/fe26a148c311ac1104527e13a289049c.png)

要检查 wordcount 程序的输出，请在终端中运行以下命令。

```
cat output.txt

```

![输出字数统计程序](img/0065da64d6c32595eb024ba9f565086d.png)