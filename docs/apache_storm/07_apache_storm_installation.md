# Apache Storm - 安装

* * *

现在让我们看看如何在您的计算机上安装 Apache Storm 框架。这里有三个主要步骤 -

*   如果您的系统上尚未安装 Java，请安装它。
*   安装ZooKeeper框架。
*   安装 Apache Storm 框架。

## 第 1 步 - 验证 Java 安装

使用以下命令检查您的系统上是否已安装 Java。

```
$ java -version

```

如果 Java 已经存在，那么您将看到它的版本号。否则，下载最新版本的 JDK。

### 步骤 1.1 - 下载 JDK

使用以下链接下载最新版本的 JDK - [www.oracle.com](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

最新版本是 JDK 8u 60，文件是**“jdk-8u60-linux-x64.tar.gz”**。将文件下载到您的计算机上。

### 步骤 1.2 - 提取文件

通常，文件被下载到**下载**文件夹中。使用以下命令提取 tar 安装程序。

```
$ cd /go/to/download/path
$ tar -zxf jdk-8u60-linux-x64.gz

```

### 步骤 1.3 - 移动到 opt 目录

要使 Java 对所有用户可用，请将提取的 java 内容移动到“/usr/local/java”文件夹。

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

现在将所有更改应用到当前正在运行的系统。

```
$ source ~/.bashrc

```

### 步骤 1.5 - Java 替代方案

使用以下命令更改 Java 替代项。

```
update-alternatives --install /usr/bin/java java /opt/jdk/jdk1.8.0_60/bin/java 100

```

### 步骤1.6

现在，使用步骤 1 中说明的验证命令**(java -version)验证 Java 安装。**

## 步骤 2 - ZooKeeper 框架安装

### 步骤 2.1 - 下载 ZooKeeper

要在您的计算机上安装 ZooKeeper 框架，请访问以下链接并下载最新版本的 ZooKeeper [http://zookeeper.apache.org/releases.html](http://zookeeper.apache.org/releases.html)

截至目前，ZooKeeper的最新版本是3.4.6（ZooKeeper-3.4.6.tar.gz）。

### 步骤 2.2 - 提取 tar 文件

使用以下命令提取 tar 文件 -

```
$ cd opt/
$ tar -zxf zookeeper-3.4.6.tar.gz
$ cd zookeeper-3.4.6
$ mkdir data

```

### 步骤 2.3 - 创建配置文件

使用命令“vi conf/zoo.cfg”打开名为“conf/zoo.cfg”的配置文件，并设置以下所有参数作为起点。

```
$ vi conf/zoo.cfg
tickTime=2000
dataDir=/path/to/zookeeper/data
clientPort=2181
initLimit=5
syncLimit=2

```

配置文件保存成功后，就可以启动ZooKeeper服务器了。

### 步骤 2.4 - 启动 ZooKeeper 服务器

使用以下命令启动 ZooKeeper 服务器。

```
$ bin/zkServer.sh start

```

执行此命令后，您将得到如下响应 -

```
$ JMX enabled by default
$ Using config: /Users/../zookeeper-3.4.6/bin/../conf/zoo.cfg
$ Starting zookeeper ... STARTED

```

### 步骤 2.5 - 启动 CLI

使用以下命令启动 CLI。

```
$ bin/zkCli.sh

```

执行上述命令后，您将连接到 ZooKeeper 服务器并得到以下响应。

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

### 步骤 2.6 - 停止 ZooKeeper 服务器

连接服务器并执行所有操作后，您可以使用以下命令停止 ZooKeeper 服务器。

```
bin/zkServer.sh stop

```

您已在计算机上成功安装 Java 和 ZooKeeper。现在让我们看看安装 Apache Storm 框架的步骤。

## 步骤 3 - Apache Storm 框架安装

### 步骤3.1 下载风暴

要在您的计算机上安装 Storm 框架，请访问以下链接并下载最新版本的 Storm [http://storm.apache.org/downloads.html](http://storm.apache.org/downloads.html)

截至目前，Storm 的最新版本是“apache-storm-0.9.5.tar.gz”。

### 步骤 3.2 - 提取 tar 文件

使用以下命令提取 tar 文件 -

```
$ cd opt/
$ tar -zxf apache-storm-0.9.5.tar.gz
$ cd apache-storm-0.9.5
$ mkdir data

```

### 步骤 3.3 - 打开配置文件

当前版本的 Storm 包含一个位于“conf/storm.yaml”的文件，用于配置 Storm 守护进程。将以下信息添加到该文件中。

```
$ vi conf/storm.yaml
storm.zookeeper.servers:
 - "localhost"
storm.local.dir: “/path/to/storm/data(any path)”
nimbus.host: "localhost"
supervisor.slots.ports:
 - 6700
 - 6701
 - 6702
 - 6703

```

应用所有更改后，保存并返回终端。

### 步骤 3.4 - 启动 Nimbus

```
$ bin/storm nimbus

```

### 步骤 3.5 - 启动 Supervisor

```
$ bin/storm supervisor

```

### 步骤3.6 启动用户界面

```
$ bin/storm ui

```

启动 Storm 用户界面应用程序后，在您喜欢的浏览器中输入 URL **http://localhost:8080 ，您可以看到 Storm 集群信息及其运行拓扑。**该页面应类似于以下屏幕截图。

![斯特罗姆用户界面](img/053337760cbb877a593f6489eeee7e31.png)