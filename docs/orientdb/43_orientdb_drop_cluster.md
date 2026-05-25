# OrientDB - 删除集群

* * *

**“删除集群”**命令会删除集群及其所有相关内容。此操作是永久的且可回滚。

以下语句是 Drop Cluster 命令的基本语法。

```
DROP CLUSTER <cluster-name>|<cluster-id>

```

其中**<cluster-name>**定义要删除的集群的名称，**<cluster-id>**定义要删除的集群的 ID。

## 例子

尝试以下命令删除 Sales 集群。

```
orientdb> DROP CLUSTER Sales 

```

如果上述查询执行成功，您将得到以下输出。

```
Cluster dropped successfully

```