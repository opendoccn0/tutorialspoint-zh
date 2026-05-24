# Apache Kafka - 安装步骤

* * *

以下是在您的计算机上安装 Java 的步骤。

## 第 1 步 - 验证 Java 安装

希望您现在已经在计算机上安装了 java，因此您只需使用以下命令进行验证即可。

```
$ java -version

```

如果您的机器上成功安装了java，您可以看到已安装的Java的版本。

### 步骤 1.1 - 下载 JDK

如果未下载Java，请访问以下链接下载最新版本的JDK并下载最新版本。

[http://www.oracle.com/technetwork/java/javase/downloads/index.html](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

现在最新版本是JDK 8u 60，文件是“jdk-8u60-linux-x64.tar.gz”。请将文件下载到您的计算机上。

### 步骤 1.2 - 提取文件

通常，正在下载的文件存储在下载文件夹中，验证它并使用以下命令提取 tar 安装程序。

```
$ cd /go/to/download/path
$ tar -zxf jdk-8u60-linux-x64.gz

```

### 步骤 1.3 - 移至 Opt 目录

要使 java 对所有用户可用，请将提取的 java 内容移动到<q>usr/local/java</q> / 文件夹。

```
$ su
password: (type password of root user)
$ mkdir /opt/jdk
$ mv jdk-1.8.0_60 /opt/jdk/

```

### 步骤 1.4 - 设置路径

要设置路径和 JAVA_HOME 变量，请将以下命令添加到 ~/.bashrc 文件中。

```
export JAVA_HOME =/usr/jdk/jdk-1.8.0_60
export PATH=$PATH:$JAVA_HOME/bin

```

现在将所有更改应用到当前运行的系统中。

```
$ source ~/.bashrc

```

### 步骤 1.5 - Java 替代方案

使用以下命令更改 Java 替代方案。

```
update-alternatives --install /usr/bin/java java /opt/jdk/jdk1.8.0_60/bin/java 100

```

**步骤 1.6** - 现在使用步骤 1 中解释的验证命令（java -version）验证 java。

## 步骤 2 - ZooKeeper 框架安装

### 步骤 2.1 - 下载 ZooKeeper

要在您的计算机上安装 ZooKeeper 框架，请访问以下链接并下载最新版本的 ZooKeeper。

[http://zookeeper.apache.org/releases.html](http://zookeeper.apache.org/releases.html)

截至目前，ZooKeeper 的最新版本是 3.4.6 (ZooKeeper-3.4.6.tar.gz)。

### 步骤 2.2 - 提取 tar 文件

使用以下命令提取 tar 文件

```
$ cd opt/
$ tar -zxf zookeeper-3.4.6.tar.gz
$ cd zookeeper-3.4.6
$ mkdir data

```

### 步骤 2.3 - 创建配置文件

<q>使用命令 vi “ conf/zoo.cfg” 打开名为 conf/</q> zoo.cfg的配置文件，并将以下所有参数设置为起点。

```
$ vi conf/zoo.cfg
tickTime=2000
dataDir=/path/to/zookeeper/data
clientPort=2181
initLimit=5
syncLimit=2

```

配置文件保存成功并再次返回终端后，就可以启动zookeeper服务器了。

### 步骤 2.4 - 启动 ZooKeeper 服务器

```
$ bin/zkServer.sh start

```

执行此命令后，您将得到如下所示的响应 -

```
$ JMX enabled by default
$ Using config: /Users/../zookeeper-3.4.6/bin/../conf/zoo.cfg
$ Starting zookeeper ... STARTED

```

### 步骤 2.5 - 启动 CLI

```
$ bin/zkCli.sh

```

输入上述命令后，您将连接到zookeeper服务器并得到以下响应。

```
Connecting to localhost:2181
................
................
................
Welcome to ZooKeeper!
................
................
WATCHER::
WatchedEvent state:SyncConnected type: None path:null
[zk: localhost:2181(CONNECTED) 0]

```

### 步骤 2.6 - 停止 Zookeeper 服务器

连接服务器并执行所有操作后，您可以使用以下命令停止 Zookeeper 服务器 -

```
$ bin/zkServer.sh stop

```

现在您已经在计算机上成功安装了 Java 和 ZooKeeper。让我们看看安装 Apache Kafka 的步骤。

## 第 3 步 - Apache Kafka 安装

让我们继续执行以下步骤，在您的计算机上安装 Kafka。

### 步骤 3.1 - 下载 Kafka

要在您的计算机上安装 Kafka，请单击以下链接 -

[https://www.apache.org/dyn/closer.cgi?path=/kafka/0.9.0.0/kafka_2.11-0.9.0.0.tgz](https://www.apache.org/dyn/closer.cgi?path=/kafka/0.9.0.0/kafka_2.11-0.9.0.0.tgz)

现在最新版本即**kafka_2.11_0.9.0.0.tgz**将下载到您的计算机上。

### 步骤 3.2 - 提取 tar 文件

使用以下命令提取 tar 文件 -

```
$ cd opt/
$ tar -zxf kafka_2.11.0.9.0.0 tar.gz
$ cd kafka_2.11.0.9.0.0

```

现在您已经在计算机上下载了最新版本的 Kafka。

### 步骤 3.3 - 启动服务器

您可以通过发出以下命令来启动服务器 -

```
$ bin/kafka-server-start.sh config/server.properties

```

服务器启动后，您将在屏幕上看到以下响应 -

```
$ bin/kafka-server-start.sh config/server.properties
[2016-01-02 15:37:30,410] INFO KafkaConfig values:
request.timeout.ms = 30000
log.roll.hours = 168
inter.broker.protocol.version = 0.9.0.X
log.preallocate = false
security.inter.broker.protocol = PLAINTEXT
…………………………………………….
…………………………………………….

```

## 第 4 步 - 停止服务器

执行完所有操作后，您可以使用以下命令停止服务器 -

```
$ bin/kafka-server-stop.sh config/server.properties

```

现在我们已经讨论了 Kafka 的安装，我们可以在下一章中学习如何对 Kafka 进行基本操作。