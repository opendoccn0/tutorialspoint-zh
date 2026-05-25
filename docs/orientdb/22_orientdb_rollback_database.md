# OrientDB - 回滚数据库

* * *

在本章中，您将学习如何通过 OrientDB 命令行界面回滚未提交的事务。

以下语句是回滚数据库命令的基本语法。

```
ROLLBACK

```

**注意**- 仅在连接到特定数据库并开始事务后才能使用此命令。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。我们将看到回滚事务的操作并使用事务存储记录。

**首先，使用以下BEGIN**命令启动事务。

```
orientdb {db = demo}> BEGIN

```

然后，使用以下命令将一条记录插入到员工表中，其值 id = 12 且 name = satish.P。

```
orientdb> INSERT INTO employee (id, name) VALUES (12, 'satish.P')

```

您可以使用以下命令从 Employee 表中检索记录。

```
orientdb> SELECT FROM employee WHERE name LIKE '%.P'

```

如果该命令执行成功，您将得到以下输出。

```
---+-------+-------------------- 
 # | ID   | name 
---+-------+-------------------- 
 0 | 12   | satish.P 
---+-------+-------------------- 
1 item(s) found. Query executed in 0.076 sec(s). 

```

您现在可以使用以下命令回滚此事务。

```
orientdb> ROLLBACK

```

再次检查选择查询以从员工表中检索相同的记录。

```
orientdb> SELECT FROM employee WHERE name LIKE '%.P'

```

如果回滚执行成功，您将在输出中找到 0 条记录。

```
0 item(s) found. Query executed in 0.037 sec(s). 

```