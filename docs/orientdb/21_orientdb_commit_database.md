# OrientDB - 提交数据库

* * *

与RDBMS类似，OrientDB也提供了Commit和Rollback等事务概念。**提交**是指通过将所有更改保存到数据库来关闭事务。**回滚**是指将数据库状态恢复到您打开事务时的状态。

以下语句是 Commit 数据库命令的基本语法。

```
COMMIT 

```

**注意**- 仅在连接到特定数据库并开始事务后才能使用此命令。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。我们将看到提交事务的操作以及使用事务存储记录的操作。

**首先，使用以下BEGIN**命令启动事务。

```
orientdb {db = demo}> BEGIN

```

然后，使用以下命令将一条记录插入到员工表中，其值 id = 12 且 name = satish.P。

```
orientdb> INSERT INTO employee (id, name) VALUES (12, 'satish.P')

```

您可以使用以下命令来提交事务。

```
orientdb> commit

```

如果此事务成功提交，您将得到以下输出。

```
Transaction 2 has been committed in 4ms

```