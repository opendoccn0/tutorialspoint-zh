# OrientDB - 改变集群

`Alter Cluster`命令是更新现有集群上的属性。在本章中，您可以学习如何添加或修改集群的属性。

以下语句是`Alter Cluster`命令的基本语法。

```
ALTER CLUSTER <cluster> <attribute-name> <attribute-value>
```

以下是有关上述语法中的选项的详细信息。

`<cluster>` - 定义集群名称。
`<attribute-name>` - 定义要更改的属性。
`<attribute-value>` - 定义要为此属性设置的值。

以下表格格式提供了可与`Alter cluster`命令一起使用的受支持属性的列表。

| 姓名 | 类型 | 描述 |
| --- | --- | --- |
| `NAME` | `STRING` | 更改集群名称。 |
| `STATUS` | `STRING` | 更改集群状态。允许的值为`ONLINE`和`OFFLINE`。默认情况下，集群处于在线状态。 |
| `COMPRESSION` | `STRING` | 定义要使用的压缩类型。允许的值为`NOTHING`、`SNAPPY`、`GZIP`以及`OCompressionFactory`类中注册的任何其他压缩类型。 |
| `USE_WAL` | `BOOLEAN` | 定义`OrientDB`对集群进行操作时是否使用`Journal`。 |
| `RECORD_GROW_FACTOR` | `INTEGER` | 定义增长因子以在创建记录时节省更多空间。当您使用附加信息更新记录时，您可能会发现这很有用。 |
| `RECORD_OVERFLOW_GROW_FACTOR` | `INTEGER` | 定义更新的增长因子。当达到大小限制时，将使用此设置来获取更多空间（因子 > 1）。 |
| `CONFLICTSTRATEGY` | `STRING` | 定义在`OrientDB MVCC`发现针对旧记录执行的更新或删除操作时用于处理冲突的策略。 |

下表提供了冲突策略列表。

| 先生。 | 策略与描述 |
| --- | --- |
| 1 | `VERSION` 当版本不同时抛出异常。这是默认设置。 |
| 2 | `CONTENT` 如果版本不同，它会检查内容是否发生更改，否则会使用最高版本以避免引发异常。 |
| 3 | `AUTOMERGE` 合并更改。 |

## 例子

尝试以下示例查询来了解`Alter cluster`命令。

执行以下命令将集群名称从`Employee`更改为`Employee2`。

```
orientdb {db = demo}> ALTER CLUSTER Employee NAME Employee2
```

如果上述命令执行成功，您将得到以下输出。

```
Cluster updated successfully
```

执行以下命令，使用集群`ID`将集群名称从`Employee2`更改为`Employee`。

```
orientdb {db = demo}> ALTER CLUSTER 12 NAME Employee
```

如果上述命令执行成功，您将得到以下输出。

```
Cluster updated successfully
```

执行以下命令将集群冲突策略更改为`automerge`。

```
orientdb {db = demo}> ALTER CLUSTER V CONFICTSTRATEGY automerge
```

如果上述命令执行成功，您将得到以下输出。

```
Cluster updated successfully
```