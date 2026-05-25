# OrientDB - 截断集群

* * *

**Truncate Cluster**命令删除集群的所有记录。

以下语句是 Truncate Cluster 命令的基本语法。

```
TRUNCATE CLUSTER <cluster-name>

```

其中**<cluster-name>**是集群的名称。

## 例子

尝试以下查询来截断名为 sales 的集群。

```
Orientdb {db = demo}> TRUNCATE CLUSTER Profile

```

如果上述查询执行成功，您将得到以下输出。

```
Cluster truncated successfully.

```