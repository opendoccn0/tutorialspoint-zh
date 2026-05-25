# OrientDB - 删除记录

* * *

**删除记录**命令用于从数据库中彻底删除一条或多条记录。

以下语句是删除命令的基本语法。

```
DELETE FROM <Class>|cluster:<cluster>|index:<index> 
   [LOCK <default|record>] 
   [RETURN <returning>] 
   [WHERE <Condition>*] 
   [LIMIT <MaxRecords>] 
   [TIMEOUT <timeout>]

```

以下是有关上述语法中的选项的详细信息。

**LOCK** - 指定如何在加载和更新之间锁定记录。我们有两个选项来指定**Default**和**Record**。

**RETURN** - 指定要返回的表达式而不是记录数。

**LIMIT** - 定义要更新的最大记录数。

**TIMEOUT** - 定义您希望允许更新在超时之前运行的时间。

**注意**- 不要使用 DELETE 删除顶点或边，因为它会影响图形的完整性。

## 例子

让我们考虑一下 Customer 表。

| 先生。 | 姓名 | 年龄 |
| 1 | 萨蒂什 | 25 |
| 2 | 克里希纳 | 26 |
| 3 | 基兰 | 29 |
| 4 | 贾维德 | 21 |

尝试以下查询来删除 id = 4 的记录。

```
orientdb {db = demo}> DELETE FROM Customer WHERE id = 4

```

如果上述查询执行成功，您将得到以下输出。

```
Delete 1 record(s) in 0.008000 sec(s).

```

要检查 Customer 表的记录，可以使用以下查询。

```
Orientdb {db = demo}> SELECT FROM Customer

```

如果上述查询执行成功，您将得到以下输出。

```
----+-----+--------+----+-------+---- 
#   |@RID |@CLASS  |id  |name   |age  
----+-----+--------+----+-------+---- 
0   |#11:0|Customer|1   |satish |25   
1   |#11:1|Customer|2   |krishna|26   
2   |#11:2|Customer|3   |kiran  |29 
----+-----+--------+----+-------+---- 

```