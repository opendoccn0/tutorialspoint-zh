# Apache Kafka - 基本操作

* * *

首先让我们开始实现<q>单节点单代理</q>配置，然后将我们的设置迁移到单节点多代理配置。

希望您现在已经在计算机上安装了 Java、ZooKeeper 和 Kafka。在进行 Kafka 集群设置之前，首先您需要启动 ZooKeeper，因为 Kafka 集群使用 ZooKeeper。

## 启动动物园管理员

打开一个新终端并输入以下命令 -

```
bin/zookeeper-server-start.sh config/zookeeper.properties

```

要启动 Kafka Broker，请输入以下命令 -

```
bin/kafka-server-start.sh config/server.properties

```

启动 Kafka Broker 后，在 ZooKeeper 终端上输入命令<q>jps</q>，您将看到以下响应 -

```
821 QuorumPeerMain
928 Kafka
931 Jps

```

现在您可以看到终端上运行着两个守护进程，其中 QuorumPeerMain 是 ZooKeeper 守护进程，另一个是 Kafka 守护进程。

## 单节点单代理配置

在此配置中，您有一个 ZooKeeper 和代理 ID 实例。以下是配置它的步骤 -

**创建 Kafka 主题- Kafka 提供了一个名为**<q>kafka-topics.sh</q>的命令行实用程序来在服务器上创建主题。打开新终端并输入以下示例。

**句法**

```
bin/kafka-topics.sh --create --zookeeper localhost:2181 --replication-factor 1 
--partitions 1 --topic topic-name

```

**例子**

```
bin/kafka-topics.sh --create --zookeeper localhost:2181 --replication-factor 1   
--partitions 1 --topic Hello-Kafka

```

我们刚刚创建了一个名为<q>Hello-Kafka</q>的主题，该主题具有单个分区和一个副本因子。上面创建的输出将类似于以下输出 -

**输出**- 创建主题<q>Hello-Kafka</q>

创建主题后，您可以在 Kafka 代理终端窗口中获​​取通知以及 config/server.properties 文件中的“/tmp/kafka-logs/”中指定的已创建主题的日志。

## 主题列表

要获取 Kafka 服务器中的主题列表，您可以使用以下命令 -

**句法**

```
bin/kafka-topics.sh --list --zookeeper localhost:2181

```

**输出**

```
Hello-Kafka

```

由于我们已经创建了一个主题，因此它只会列出<q>Hello-Kafka</q>。假设，如果您创建多个主题，您将在输出中获得主题名称。

### 启动Producer发送消息

**句法**

```
bin/kafka-console-producer.sh --broker-list localhost:9092 --topic topic-name

```

从上面的语法来看，生产者命令行客户端需要两个主要参数 -

**Broker-list** - 我们要将消息发送到的代理列表。在这种情况下，我们只有一名经纪人。Config/server.properties 文件包含代理端口 ID，因为我们知道我们的代理正在侦听端口 9092，因此您可以直接指定它。

主题名称- 这是主题名称的示例。

**例子**

```
bin/kafka-console-producer.sh --broker-list localhost:9092 --topic Hello-Kafka

```

生产者将等待来自标准输入的输入并发布到 Kafka 集群。默认情况下，每个新行都会作为新消息发布，然后在<q>config/ Producer.properties</q>文件中指定默认生产者属性。现在您可以在终端中输入几行消息，如下所示。

**输出**

```
$ bin/kafka-console-producer.sh --broker-list localhost:9092 
--topic Hello-Kafka[2016-01-16 13:50:45,931] 
WARN property topic is not valid (kafka.utils.Verifia-bleProperties)
Hello
My first message

```

```
My second message

```

### 启动Consumer接收消息

<q>与生产者类似，默认的消费者属性在config/consumer.proper-ties</q>文件中指定。打开一个新终端并输入以下语法来使用消息。

**句法**

```
bin/kafka-console-consumer.sh --zookeeper localhost:2181 —topic topic-name 
--from-beginning

```

**例子**

```
bin/kafka-console-consumer.sh --zookeeper localhost:2181 —topic Hello-Kafka 
--from-beginning

```

**输出**

```
Hello
My first message
My second message

```

最后，您可以从生产者的终端输入消息并看到它们出现在消费者的终端中。到目前为止，您对具有单个代理的单节点集群有了很好的了解。现在让我们继续讨论多个代理配置。

## 单节点多代理配置

在继续进行多代理集群设置之前，首先启动 ZooKeeper 服务器。

**创建多个 Kafka 代理**- 我们在 config/server.properties 中已有一个 Kafka 代理实例。现在我们需要多个代理实例，因此将现有的 server.prop-erties 文件复制到两个新的配置文件中，并将其重命名为 server-one.properties 和 server-two.prop-erties。然后编辑这两个新文件并分配以下更改 -

### 配置/服务器-one.properties

```
# The id of the broker. This must be set to a unique integer for each broker.
broker.id=1
# The port the socket server listens on
port=9093
# A comma seperated list of directories under which to store log files
log.dirs=/tmp/kafka-logs-1

```

### 配置/服务器两个.properties

```
# The id of the broker. This must be set to a unique integer for each broker.
broker.id=2
# The port the socket server listens on
port=9094
# A comma seperated list of directories under which to store log files
log.dirs=/tmp/kafka-logs-2

```

**启动多个代理**- 在三台服务器上进行所有更改后，然后打开三个新终端来一一启动每个代理。

```
Broker1
bin/kafka-server-start.sh config/server.properties
Broker2
bin/kafka-server-start.sh config/server-one.properties
Broker3
bin/kafka-server-start.sh config/server-two.properties

```

现在我们的机器上运行着三个不同的代理。自己尝试一下，通过在 ZooKeeper 终端上输入**jps**来检查所有守护进程，然后您将看到响应。

## 创建主题

让我们将此主题的复制因子值指定为 3，因为我们正在运行三个不同的代理。如果您有两个代理，则分配的副本值将为两个。

**句法**

```
bin/kafka-topics.sh --create --zookeeper localhost:2181 --replication-factor 3 
-partitions 1 --topic topic-name

```

**例子**

```
bin/kafka-topics.sh --create --zookeeper localhost:2181 --replication-factor 3 
-partitions 1 --topic Multibrokerapplication

```

**输出**

```
created topic “Multibrokerapplication”

```

<q>描述</q>命令用于检查哪个代理正在侦听当前创建的主题，如下所示 -

```
bin/kafka-topics.sh --describe --zookeeper localhost:2181 
--topic Multibrokerappli-cation

```

**输出**

```
bin/kafka-topics.sh --describe --zookeeper localhost:2181 
--topic Multibrokerappli-cation

Topic:Multibrokerapplication    PartitionCount:1 
ReplicationFactor:3 Configs:

Topic:Multibrokerapplication Partition:0 Leader:0 
Replicas:0,2,1 Isr:0,2,1

```

从上面的输出中，我们可以得出结论，第一行给出了所有分区的摘要，显示主题名称、分区计数和我们已经选择的复制因子。在第二行中，每个节点将成为随机选择的分区部分的领导者。

在我们的例子中，我们看到我们的第一个经纪人（broker.id 0）是领导者。那么 Replicas:0,2,1 意味着所有代理都复制该主题，最后<q>Isr是</q><q>同步</q>副本的集合。嗯，这是当前存活并被领导者追上的副本的子集。

### 启动Producer发送消息

此过程与单一代理设置中的过程相同。

**例子**

```
bin/kafka-console-producer.sh --broker-list localhost:9092 
--topic Multibrokerapplication

```

**输出**

```
bin/kafka-console-producer.sh --broker-list localhost:9092 --topic Multibrokerapplication
[2016-01-20 19:27:21,045] WARN Property topic is not valid (kafka.utils.Verifia-bleProperties)
This is single node-multi broker demo
This is the second message

```

### 启动Consumer接收消息

此过程与单一代理设置中所示的过程相同。

**例子**

```
bin/kafka-console-consumer.sh --zookeeper localhost:2181 
—topic Multibrokerapplica-tion --from-beginning

```

**输出**

```
bin/kafka-console-consumer.sh --zookeeper localhost:2181 
—topic Multibrokerapplica-tion —from-beginning
This is single node-multi broker demo
This is the second message

```

## 主题基本操作

本章我们将讨论各种基本主题操作。

### 修改主题

正如您已经了解如何在 Kafka 集群中创建主题。现在让我们使用以下命令修改创建的主题

**句法**

```
bin/kafka-topics.sh —zookeeper localhost:2181 --alter --topic topic_name 
--parti-tions count

```

**例子**

```
We have already created a topic “Hello-Kafka” with single partition count and one replica factor. 
Now using “alter” command we have changed the partition count.
bin/kafka-topics.sh --zookeeper localhost:2181 
--alter --topic Hello-kafka --parti-tions 2

```

**输出**

```
WARNING: If partitions are increased for a topic that has a key, 
the partition logic or ordering of the messages will be affected
Adding partitions succeeded!

```

### 删除主题

要删除主题，您可以使用以下语法。

**句法**

```
bin/kafka-topics.sh --zookeeper localhost:2181 --delete --topic topic_name

```

**例子**

```
bin/kafka-topics.sh --zookeeper localhost:2181 --delete --topic Hello-kafka

```

**输出**

```
> Topic Hello-kafka marked for deletion

```

**注意 -如果****delete.topic.enable**未设置为 true，这不会产生任何影响