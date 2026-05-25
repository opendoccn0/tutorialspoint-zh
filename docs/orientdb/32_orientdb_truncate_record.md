# OrientDB - 截断记录

* * *

**截断记录**命令用于删除特定记录的值。

以下语句是 Truncate 命令的基本语法。

```
TRUNCATE RECORD <rid>* 

```

其中**<rid>** * 表示要截断的记录 ID。您可以使用多个以逗号分隔的 Rids 来截断多条记录。它返回被截断的记录数。

## 例子

让我们考虑一下我们在前一章中使用的同一个 Customer 表。

| 先生。 | 姓名 | 年龄 |
| 1 | 萨蒂什 | 25 |
| 2 | 克里希纳 | 26 |
| 3 | 基兰 | 29 |
| 4 | 贾维德 | 21 |
| 5 | 拉贾 | 28 |

尝试以下查询来截断记录 ID #11:4 的记录。

```
Orientdb {db = demo}> TRUNCATE RECORD #11:4

```

如果上述查询执行成功，您将得到以下输出。

```
Truncated 1 record(s) in 0.008000 sec(s).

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
3   |#11:3|Customer|4   |javeed |21 
----+-----+--------+----+-------+----

```