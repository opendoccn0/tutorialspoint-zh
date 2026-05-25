# OrientDB - 更新边缘

* * *

**更新边**命令用于更新当前数据库中的边记录。**如果您更新out**和**in**属性，除了检查和维护图形与顶点的一致性之外，这相当于实际的更新命令。

以下语句是 Update Edge 命令的基本语法。

```
UPDATE EDGE <edge>  
   [SET|INCREMENT|ADD|REMOVE|PUT <field-name> = <field-value> [,]*]|[CONTENT|MERGE <JSON>] 
   [RETURN <returning> [<returning-expression>]] 
   [WHERE <conditions>] 
   [LOCK default|record] 
   [LIMIT <max-records>] [TIMEOUT <timeout>]

```

以下是有关上述语法中的选项的详细信息。

**<edge>** - 定义要更新的边缘。您可以选择按**类**更新边的类、按簇更新边的**簇（使用 CLUSTER 前缀）或****按记录 ID**更新边的记录 ID。

**SET** - 将字段更新为给定值。

**INCRMENT** - 将给定字段增加值。

**ADD** - 定义要添加到字段集合中的项目。

**REMOVE** - 定义要从字段集合中删除的项目。

**PUT** - 定义要放入地图字段的条目。

**RETURN** - 定义运行更新后要返回的表达式。

**WHERE** - 定义过滤条件。

**LOCK** - 定义记录在加载和更新之间如何锁定。

**LIMIT** - 定义最大记录数。

## 例子

让我们考虑一个示例，通过从区域 Id = 001 且人员名称 = Krishna 的地址表中获取数据来更新人员类中名为“地址”的边。

```
orientdb> UPDATE EDGE address SET out = (SELECT FROM Address WHERE areaID = 001) 
WHERE name = 'krishna'

```

如果上述查询执行成功，您将得到以下输出。

```
Updated edge '[address[#10:3][#11:3->#14:2]]' in 0.012000 sec(s)

```