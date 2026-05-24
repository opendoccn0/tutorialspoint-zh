# Hadoop - HDFS 操作

* * *

## 启动HDFS

首先，您必须格式化配置的 HDFS 文件系统，打开 namenode（HDFS 服务器），然后执行以下命令。

```
$ hadoop namenode -format 

```

格式化HDFS后，启动分布式文件系统。以下命令将启动名称节点以及数据节点作为集群。

```
$ start-dfs.sh 

```

## 列出 HDFS 中的文件

在服务器中加载信息后，我们可以使用**'ls'**查找目录中的文件列表、文件的状态。**下面给出的是ls**的语法，您可以将其作为参数传递给目录或文件名。

```
$ $HADOOP_HOME/bin/hadoop fs -ls <args>

```

## 将数据插入HDFS

假设我们在本地系统中名为 file.txt 的文件中有数据，该文件应该保存在 hdfs 文件系统中。按照下面给出的步骤在 Hadoop 文件系统中插入所需的文件。

### 步骤1

您必须创建一个输入目录。

```
$ $HADOOP_HOME/bin/hadoop fs -mkdir /user/input 

```

### 第2步

使用 put 命令将数据文件从本地系统传输并存储到 Hadoop 文件系统。

```
$ $HADOOP_HOME/bin/hadoop fs -put /home/file.txt /user/input 

```

### 步骤3

您可以使用 ls 命令验证该文件。

```
$ $HADOOP_HOME/bin/hadoop fs -ls /user/input 

```

## 从 HDFS 检索数据

**假设我们在 HDFS 中有一个名为outfile**的文件。下面给出了从 Hadoop 文件系统检索所需文件的简单演示。

### 步骤1

**首先，使用cat**命令查看 HDFS 中的数据。

```
$ $HADOOP_HOME/bin/hadoop fs -cat /user/output/outfile 

```

### 第2步

**使用get**命令将文件从 HDFS 获取到本地文件系统。

```
$ $HADOOP_HOME/bin/hadoop fs -get /user/output/ /home/hadoop_tp/ 

```

## 关闭HDFS

您可以使用以下命令关闭 HDFS。

```
$ stop-dfs.sh 

```