# Zookeeper - 安装

* * *

在安装 ZooKeeper 之前，请确保您的系统正在以下任何操作系统上运行 -

*   **任何 Linux 操作系统**- 支持开发和部署。它是演示应用程序的首选。

*   **Windows 操作系统**- 仅支持开发。

*   **Mac OS** - 仅支持开发。

ZooKeeper 服务器是用 Java 创建的，并在 JVM 上运行。您需要使用 JDK 6 或更高版本。

现在，按照下面给出的步骤在您的计算机上安装 ZooKeeper 框架。

## 第 1 步：验证 Java 安装

我们相信您的系统上已经安装了 Java 环境。只需使用以下命令验证即可。

```
$ java -version

```

如果您的计算机上安装了 Java，那么您可以看到已安装 Java 的版本。否则，请按照下面给出的简单步骤安装最新版本的 Java。

### 步骤1.1：下载JDK

通过访问以下链接下载最新版本的JDK并下载最新版本。[爪哇](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

最新版本（编写本教程时）是 JDK 8u 60，文件是“jdk-8u60-linuxx64.tar.gz”。请将文件下载到您的计算机上。

### 步骤1.2：解压文件

通常，文件会下载到**下载**文件夹中。验证它并使用以下命令提取 tar 设置。

```
$ cd /go/to/download/path
$ tar -zxf jdk-8u60-linux-x64.gz

```

### 步骤1.3：移动到opt目录

要使 Java 对所有用户可用，请将提取的 java 内容移动到“/usr/local/java”文件夹。

```
$ su 
password: (type password of root user)
$ mkdir /opt/jdk
$ mv jdk-1.8.0_60 /opt/jdk/

```

### 步骤1.4：设置路径

要设置路径和 JAVA_HOME 变量，请将以下命令添加到 ~/.bashrc 文件中。

```
export JAVA_HOME = /usr/jdk/jdk-1.8.0_60
export PATH=$PATH:$JAVA_HOME/bin

```

现在，将所有更改应用到当前正在运行的系统中。

```
$ source ~/.bashrc

```

### 步骤 1.5：Java 替代方案

使用以下命令更改 Java 替代项。

```
update-alternatives --install /usr/bin/java java /opt/jdk/jdk1.8.0_60/bin/java 100

```

### 步骤1.6

使用步骤 1 中说明的验证命令**(java -version)**验证 Java 安装。

## 第2步：ZooKeeper框架安装

### 步骤2.1：下载ZooKeeper

要在您的计算机上安装 ZooKeeper 框架，请访问以下链接并下载最新版本的 ZooKeeper。[http://zookeeper.apache.org/releases.html](http://zookeeper.apache.org/releases.html)

截至目前，ZooKeeper的最新版本是3.4.6（ZooKeeper-3.4.6.tar.gz）。

### 步骤2.2：解压tar文件

使用以下命令提取 tar 文件 -

```
$ cd opt/
$ tar -zxf zookeeper-3.4.6.tar.gz
$ cd zookeeper-3.4.6
$ mkdir data

```

### 步骤2.3：创建配置文件

使用命令**vi** **conf/zoo.cfg**打开名为 conf/zoo.cfg 的配置文件，并将以下所有参数设置为起点。

 **```
$ vi conf/zoo.cfg

tickTime = 2000
dataDir = /path/to/zookeeper/data
clientPort = 2181
initLimit = 5
syncLimit = 2

```

配置文件保存成功后，再次返回终端。您现在可以启动 Zookeeper 服务器。

### 步骤2.4：启动ZooKeeper服务器

执行以下命令 -

```
$ bin/zkServer.sh start

```

执行此命令后，您将得到如下响应 -

```
$ JMX enabled by default
$ Using config: /Users/../zookeeper-3.4.6/bin/../conf/zoo.cfg
$ Starting zookeeper ... STARTED

```

### 步骤 2.5：启动 CLI

输入以下命令 -

```
$ bin/zkCli.sh

```

输入上述命令后，您将连接到 ZooKeeper 服务器，并且您应该得到以下响应。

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

### 停止 ZooKeeper 服务器

连接服务器并执行所有操作后，您可以使用以下命令停止zookeeper服务器。

```
$ bin/zkServer.sh stop

```**