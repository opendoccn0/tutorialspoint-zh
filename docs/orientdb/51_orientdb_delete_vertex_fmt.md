# OrientDB - 删除顶点

**删除顶点**命令用于从数据库中删除顶点。删除时，它会检查并维护与边的一致性，并删除对已删除顶点的所有交叉引用（与边）。

以下语句是删除顶点命令的基本语法。

```
DELETE VERTEX <vertex> [WHERE <conditions>] 
[LIMIT <MaxRecords>>] [BATCH <batch-size>]
```

以下是有关上述语法中的选项的详细信息。

`<vertex>` - 使用其类、记录 ID 或通过子查询定义要删除的顶点。

`WHERE` - 过滤条件以确定命令删除哪些记录。

`LIMIT` - 定义要删除的最大记录数。

`BATCH` - 定义命令一次删除多少条记录，允许您将大型事务分解为较小的块以节省内存使用量。

## 例子

尝试以下命令以了解如何删除单个顶点或多个顶点。

### 删除单个顶点

执行以下命令删除顶点`#14:1`。

```
orientdb> DELETE VERTEX #14:1
```

如果上述命令执行成功，您将得到以下输出。

```
Delete record(s) '1' in 0.005000 sec(s)
```

### 删除类中所有标记的顶点

执行以下命令从类`Customer`中删除标有属性`isSpam`的所有顶点。

```
orientdb> DELETE VERTEX Customer WHERE isSpam = TRUE
```

如果上述命令执行成功，您将得到以下输出。

```
Delete record(s) '3' in 0.005000 sec(s)
```