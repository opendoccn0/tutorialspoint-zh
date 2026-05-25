# OrientDB - 创建边缘

* * *

**在 OrientDB 中，边的**概念就像借助某些属性的顶点之间的关系一样。边和顶点是图数据库的主要组成部分。它在边缘上应用多态性。边的基类是 E。在实现边时，如果源或目标顶点丢失或不存在，则事务将回滚。

以下语句是创建边缘命令的基本语法。

```
CREATE EDGE <class> [CLUSTER <cluster>] FROM <rid>|(<query>)|[<rid>]* TO <rid>|(<query>)|[<rid>]* 
     [SET <field> = <expression>[,]*]|CONTENT {<JSON>} 
     [RETRY <retry> [WAIT <pauseBetweenRetriesInMs]] [BATCH <batch-size>]

```

以下是有关上述语法中的选项的详细信息。

**<class>** - 定义边的类名称。

**<cluster>** - 定义要在其中存储边的集群。

**JSON** - 提供要设置为记录的 JSON 内容。

**RETRY** - 定义发生冲突时重试的次数。

**WAIT** - 定义重试之间的延迟时间（以毫秒为单位）。

**BATCH** - 定义是否将命令分解为更小的块以及批次的大小。

## 例子

执行以下查询在两个顶点 #9:0 和 #14:0 之间创建一条边 E。

```
orientdb> CREATE EDGE FROM #11:4 TO #13:2

```

如果上述查询执行成功，您将得到以下输出。

```
Created edge '[e[#10:0][#9:0->#14:0]]' in 0.012000 sec(s)

```

执行以下查询以创建新的边类型和新类型的边。

```
orientdb> CREATE CLASS E1 EXTENDS E 
orientdb> CREATE EDGE E1 FROM #10:3 TO #11:4

```

如果上述查询执行成功，您将得到以下输出。

```
Created edge '[e[#10:1][#10:3->#11:4]]' in 0.011000 sec(s) 

```