# OrientDB - 函数

本章介绍了OrientDB中不同类型函数的完整参考。下表定义了函数列表，按其功能进行分类。

## 图函数

| Sr.No. | 函数名称和描述 |
| :--- | :--- |
| 1 | `out()`：获取从当前记录开始的相邻传出顶点作为 Vertex。<br>**语法** - `out([<label-1>][,<label-n>]*)` |
| 2 | `in()`：获取从当前记录开始的相邻传入顶点作为 Vertex。<br>**语法** - `in([<label-1>][,<label-n>]*)` |
| 3 | `both()`：获取从当前记录开始的相邻传出和传入顶点作为 Vertex。<br>**语法** - `both([<label1>][,<label-n>]*)` |
| 4 | `outE()`：获取从当前记录开始的相邻出边作为 Vertex。<br>**语法** - `outE([<label1>][,<label-n>]*)` |
| 5 | `inE()`：获取从当前记录开始的相邻传入边作为 Vertex。<br>**语法** - `inE([<label1>][,<label-n>]*)` |
| 6 | `bothE()`：获取从当前记录开始的相邻出边和入边作为 Vertex。<br>**语法** - `bothE([<label1>][,<label-n>]*)` |
| 7 | `outV()`：获取从当前记录开始的传出顶点作为 Edge。<br>**语法** - `outV()` |
| 8 | `inV()`：从当前记录中获取传入的顶点作为 Edge。<br>**语法** - `inV()` |
| 9 | `traversedElement()`：返回遍历命令中遍历的元素。<br>**语法** - `traversedElement(<index> [,<items>])` |
| 10 | `traversedVertex()`：返回遍历命令中遍历的顶点。<br>**语法** - `traversedVertex(<index> [,<items>])` |
| 11 | `traversedEdge()`：返回遍历命令中遍历的边。<br>**语法** - `traversedEdge(<index> [,<items>])` |
| 12 | `shortestPath()`：返回两个顶点之间的最短路径。方向可以是 OUT（默认）、IN 或 BOTH。<br>**语法** - `shortestPath( <sourceVertex>, <destinationVertex> [, <direction> [, <edgeClassName>]])` |
| 13 | `dijkstra()`：使用 Dijkstra 算法返回两个顶点之间的最便宜路径。<br>**语法** - `dijkstra(<sourceVertex>, <destinationVertex>, <weightEdgeFieldName> [, <direction>])` |

尝试一些图形函数以及以下查询。

执行以下查询以获取所有车辆顶点的所有传出顶点。

```
orientdb {db = demo}>SELECT out() from Vehicle
```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------- 
 # | @class   | out 
---+----------+--------- 
 0 | Vehicle  | #11:2 
 1 | Vehicle  | #13:1 
 2 | Vehicle  | #13:4 
---+----------+--------- 
```

执行以下查询以获取来自顶点 `#11:3` 的传入和传出顶点。

```
orientdb {db = demo}>SELECT both() FROM #11:3 
```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------+------- 
 # | @class   | out    | in  
---+----------+--------+------- 
 0 | Vehicle  | #13:2  | #10:2   
---+----------+--------+-------
```

## 数学函数

| Sr.No. | 函数名称和描述 |
| :--- | :--- |
| 1 | `eval()`：计算引号（或双引号）内的表达式。<br>**语法** - `eval('<expression>')` |
| 2 | `min()`：返回最小值。如果使用多个参数调用，则返回所有参数中的最小值。<br>**语法** - `min(<field> [, <field-n>]* )` |
| 3 | `max()`：返回最大值。如果使用多个参数调用，则返回所有参数中的最大值。<br>**语法** - `max(<field> [, <field-n>]* )` |
| 4 | `sum()`：返回所有返回值的总和。<br>**语法** - `sum(<field>)` |
| 5 | `abs()`：返回绝对值。适用于 Integer、Long、Short、Double、Float、BigInteger、BigDecimal、null。<br>**语法** - `abs(<field>)` |
| 6 | `avg()`：返回平均值。<br>**语法** - `avg(<field>)` |
| 7 | `count()`：计算匹配查询条件的记录。如果字段不是 `*`，则仅在内容不为 null 时才计数记录。<br>**语法** - `count(<field>)` |
| 8 | `mode()`：返回出现频率最高的值。计算中忽略 Null 值。<br>**语法** - `mode(<field>)` |
| 9 | `median()`：返回排序后代表中间值的中间值或插值。计算中忽略 Null 值。<br>**语法** - `median(<field>)` |
| 10 | `percentile()`：返回第 n 个百分位数。计算中忽略 Null 值。<br>**语法** - `percentile(<field> [, <quantile-n>]*)` |
| 11 | `variance()`：返回方差：与平均值的平方差的平均值。<br>**语法** - `variance(<field>)` |
| 12 | `stddev()`：返回标准差：衡量数值分散程度的指标。计算中忽略 Null 值。<br>**语法** - `stddev(<field>)` |

使用以下查询尝试一些数学函数。

执行以下查询以获取所有员工的工资总和。

```
orientdb {db = demo}>SELECT SUM(salary) FROM Employee 
```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------- 
 # | @CLASS   | sum 
---+----------+--------- 
 0 | null     | 150000 
---+----------+---------
```

执行以下查询，获取所有员工的平均工资。

```
orientdb {db = demo}>SELECT avg(salary) FROM Employee
```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------- 
 # | @CLASS   | avg 
---+----------+--------- 
 0 | null     | 25 
---+----------+--------- 
```

## 集合功能

| Sr.No. | 函数名称和描述 |
| :--- | :--- |
| 1 | `set()`：向集合中添加一个值。如果该值是一个集合，则将其与集合合并，否则添加 `<value>`。<br>**语法** - `set(<field>)` |
| 2 | `map()`：在首次创建映射时向其中添加一个值。如果 `<value>` 是一个映射，则将其与映射合并，否则将 `<key>` 和 `<value>` 对作为新条目添加到映射中。<br>**语法** - `map(<key>, <value>)` |
| 3 | `list()`：在首次创建列表时向其中添加一个值。如果 `<value>` 是一个集合，则将其与列表合并，否则将 `<value>` 添加到列表中。<br>**语法** - `list(<field>)` |
| 4 | `difference()`：作为聚合或内联函数工作。如果只传递一个参数，则进行聚合，否则执行并返回作为参数接收的集合之间的差集。<br>**语法** - `difference(<field> [,<field-n>]*)` |
| 5 | `first()`：仅检索多值字段（数组、集合和映射）的第一项。对于非多值类型，仅返回该值。<br>**语法** - `first(<field>)` |
| 6 | `intersect()`：作为聚合或内联函数工作。如果只传递一个参数，则进行聚合，否则执行并返回作为参数接收的集合的交集。<br>**语法** - `intersect(<field> [,<field-n>]*)` |
| 7 | `distinct()`：仅根据您指定为参数的字段检索唯一的数据条目。与标准 SQL DISTINCT 的主要区别在于，在 OrientDB 中，可以指定一个带括号且只有一个字段的函数。<br>**语法** - `distinct(<field>)` |
| 8 | `expand()`：此函数有两种含义：<br>• 当用于集合字段时，它会展开字段中的集合并将其用作结果。<br>• 当用于链接（RID）字段时，它会扩展该链接指向的文档。<br>**语法** - `expand(<field>)` |
| 9 | `unionall()`：作为聚合或内联函数工作。如果只传递一个参数，则进行聚合，否则执行并返回作为参数接收的所有集合的并集。也适用于非集合值。<br>**语法** - `unionall(<field> [,<field-n>]*)` |
| 10 | `flatten()`：提取字段中的集合并将其用作结果。已弃用，请改用 `expand()`。<br>**语法** - `flatten(<field>)` |
| 11 | `last()`：仅检索多值字段（数组、集合和映射）的最后一项。对于非多值类型，仅返回该值。<br>**语法** - `last(<field>)` |
| 12 | `symmetricDifference()`：作为聚合或内联函数工作。如果只传递一个参数，则进行聚合，否则执行并返回作为参数接收的集合之间的对称差集。<br>**语法** - `symmetricDifference(<field> [,<field-n>]*)` |

使用以下查询尝试一些集合函数。

执行以下查询获取一组教师，授课班级为第 9 班。

```
orientdb {db = demo}>SELECT ID, set(teacher.id) AS teacherID from classess where class_id = 9 
```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------+-------------------------- 
 # | @CLASS   | id     | TeacherID 
---+----------+--------+-------------------------- 
 0 | null     | 9     |   1201, 1202, 1205, 1208 
---+----------+--------+---------------------------
```

## 其他功能

| Sr.No. | Function Name & Description |
| :--- | :--- |
| 1 | `date():` Returns a date formatting a string. `<date-as-string>` is the date in string format, and `<format>` is the date format following these rules. **Syntax** − `date( <date-as-string> [<format>] [,<timezone>] )` |
| 2 | `sysdate():` Returns the current date and time. **Syntax** − `sysdate( [<format>] [,<timezone>] )` |
| 3 | `format():` Formats a value using the `String.format()` conventions. **Syntax** − `format( <format> [,<arg1> ](,<arg-n>]*.md)` |
| 4 | `distance():` Returns the distance between two points in the globe using the Haversine algorithm. Coordinates must be degrees. **Syntax** − `distance( <x-field>, <y-field>, <x-value>, <y-value> )` |
| 5 | `ifnull():` Returns the passed field/value (or optional parameter `return_value_if_not_null`). If field/value is not null, it returns `return_value_if_null`. **Syntax** − `ifnull(<field&#124;value>, <return_value_if_null> [,<return_value_if_not_null>](,<field&.md#124;value>]*)` |
| 6 | `coalesce():` Returns the first field/value not null parameter. If no field/value is not null, returns null. **Syntax** − `coalesce(<field&#124;value> [, <field-n&#124;value-n>]*)` |
| 7 | `uuid():` Generates a UUID as a 128-bits value using the Leach-Salz variant. **Syntax** − `uuid()` |
| 8 | `if():` Evaluates a condition (first parameters) and returns the second parameter if the condition is true, the third one otherwise. **Syntax** − `if(<expression>, <result-if-true>, <result-if-false>)` |

使用以下查询尝试一些杂项函数。

执行以下查询以了解如何执行 `if` 表达式。

```sql
orientdb {db = demo}> SELECT if(eval("name = 'satish'"), "My name is satish", 
"My name is not satish") FROM Employee
```

如果上述查询执行成功，您将得到以下输出。

```
----+--------+----------------------- 
#   |@CLASS  | IF 
----+--------+----------------------- 
0   |null    |My name is satish  
1   |null    |My name is not satish 
2   |null    |My name is not satish  
3   |null    |My name is not satish  
4   |null    |My name is not satish  
----+--------+------------------------ 
```

执行以下查询以获取系统日期。

```sql
orientdb {db = demo}> SELECT SYSDATE() FROM Employee
```

如果上述查询执行成功，您将得到以下输出。

```
----+--------+----------------------- 
#   |@CLASS  | SYSDATE 
----+--------+----------------------- 
0   |null    |2016-02-10 12:05:06 
1   |null    |2016-02-10 12:05:06 
2   |null    |2016-02-10 12:05:06 
3   |null    |2016-02-10 12:05:06 
4   |null    |2016-02-10 12:05:06 
----+--------+------------------------ 
```

通过充分利用该功能，您可以轻松操作OrientDB数据。