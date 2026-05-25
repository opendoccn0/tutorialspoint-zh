# Apache Flink - 设置/安装

在开始设置/安装 Apache Flink 之前，让我们检查系统中是否安装了 Java 8。

## Java版本

![安装1](img/67175cff3e5abcfc00fc027e2b7395ef.png)

我们现在将继续下载 Apache Flink。

```shell
wget http://mirrors.estointernet.in/apache/flink/flink-1.7.1/flink-1.7.1-bin-scala_2.11.tgz
```

![安装2](img/97d19c5781ac8de412f34e4f9c4237cb.png)

现在，解压缩 tar 文件。

```shell
tar -xzf flink-1.7.1-bin-scala_2.11.tgz
```

![安装3](img/47e626a809ca6a92d80d5428836a7590.png)

进入Flink的主目录。

```shell
cd flink-1.7.1/
```

启动 Flink 集群。

```shell
./bin/start-cluster.sh
```

![安装4](img/51c0345c35862b688f3dfe33ac160baa.png)

打开 Mozilla 浏览器并访问以下 URL，它将打开 Flink Web Dashboard。

`http://本地主机:8081`

这就是 Apache Flink Dashboard 的用户界面的样子。

![Flink集群](img/7349f17f80e9f5555e07693a53b89daa.png)

现在Flink集群已经启动并运行。