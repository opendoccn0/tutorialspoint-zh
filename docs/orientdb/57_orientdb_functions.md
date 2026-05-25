# OrientDB - 函数

* * *

本章介绍了OrientDB中不同类型函数的完整参考。下表定义了函数列表，按其功能进行分类。

## 图函数

 **| 先生。 | 函数名称和描述 |
| 1 | **出去（）：**获取从当前记录开始的相邻传出顶点作为 Vertex。**语法**- out([<label-1>][,<label-n>]*) |
| 2 | **在（）：**获取从当前记录开始的相邻传入顶点作为 Vertex。**语法**- in([<label-1>][,<label-n>]*) |
| 3 | **两个都（）：**获取从当前记录开始的相邻传出和传入顶点作为 Vertex。**语法**- Both([<label1>][,<label-n>]*) |
| 4 | **输出（）：**获取从当前记录开始的相邻出边作为 Vertex。**语法**- outE([<label1>][,<label-n>]*) |
| 5 | **在E()中：**获取从当前记录开始的相邻传入边作为 Vertex。**语法**- inE([<label1>][,<label-n>]*) |
| 6 | **两者E（）：**获取从当前记录开始的相邻出边和入边作为 Vertex。**语法**- BothE([<label1>][,<label-n>]*) |
| 7 | **输出V（）：**获取从当前记录开始的传出顶点作为 Edge。**语法**- outV() |
| 8 | **inV()：**从当前记录中获取传入的顶点作为 Edge。**语法**− inV() |
| 9 | **遍历元素（）：**返回遍历命令中遍历的元素。**语法**- traversedElement(<index> [,<items>]) |
| 10 | **遍历顶点（）：**返回遍历命令中遍历的顶点。**Syntax** − traversedVertex(<index> [,<items>]) |
| 11 | **traversedEdge():**Returns the traversed edge(s) in Traverse commands.**Syntax** − traversedEdge(<index> [,<items>]) |
| 12 | **shortestPath():**Returns the shortest path between two vertices. Direction can be OUT (default), IN or BOTH.**Synatx** − shortestPath( <sourceVertex>, <destinationVertex> [, <direction> [, <edgeClassName>]]) |
| 13 | **dijkstra():**Returns the cheapest path between two vertices using the Dijkstra algorithm.**Syntax** − dijkstra(<sourceVertex>, <destinationVertex>, <weightEdgeFieldName> [, <direction>]) |**  **尝试一些图形函数以及以下查询。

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

执行以下查询以获取来自顶点 #11:3 的传入和传出顶点。

```
orientdb {db = demo}>SELECT both() FROM #11:3 

```

如果上述查询执行成功，您将得到以下输出。

```
---+----------+--------+------- 
 # | @class   | out    | in  
---+----------+--------+------- 
 0 | Vehicle  | #13:2  | #10:2   
 ---+----------+-------+-------

```

## 数学函数

 **| Sr.No. | Function Name & Description |
| 1 | **eval():**Evaluates the expression between quotes (or double quotes).**Syntax** − eval('<expression>') |
| 2 | **min():**Returns the minimum value. If invoked with more than one parameter, then it returns minimum argument value between all the arguments.**Syntax** − min(<field> [, <field-n>]* ) |
| 3 | **max():**Returns the maximum value. If invoked with more than one parameter, then returns the maximum value between all the arguments.**Syntax** − max(<field> [, <field-n>]* ) |
| 4 | **sum()**Returns the sum of all the values returned.**Syntax** − sum(<field>) |
| 5 | **abs():**Returns the absolute value. It works with Integer, Long, Short, Double, Float, BigInteger, BigDecimal, null.**Syntax** − abs(<field>) |
| 6 | **avg():**Returns the average value.**Syntax** − avg(<field>) |
| 7 | **count():**Counts the record that matches the query condition. If * is not used as a field, then the record will be counted only if the content is not null.**Syntax** − count(<field>) |
| 8 | **mode():**Returns the value that occurs with the greatest frequency. Nulls are ignored in the calculation.**Syntax** − mode(<field>) |
| 9 | **median():**Returns the middle value or an interpolated value that represents the middle value after the values are sorted. Nulls are ignored in the calculation.**Syntax** − median(<field>) |
| 10 | **percentile():**Returns the nth percentile. Null is ignored in the calculation.**Syntax** − percentile(<field> [, <quantile-n>]*) |
| 11 | **variance()**Returns the middle variance: The average of squared difference from the mean.**Syntax** − variance(<field>) |
| 12 | **stddev()**Returns the standard deviation: The measure of how spread out values are. Nulls are ignored in the calculation.**Syntax** − stddev(<field>) |**  **使用以下查询尝试一些数学函数。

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

## 收藏功能

 **| Sr.No. | Function Name & Description |
| 1 | **set():**Adds a value to a set. If the value is a collection, then it is merged with the set, otherwise <value> is added.**Syntax** − set(<field>) |
| 2 | **map():**Adds a value to a map the first time the map is created. If <value> is a map, then it is merged with the map, otherwise the pair <key> and <value> is added to map as new entry.**Syntax** − map(<key>, <value>) |
| 3 | **ist():**Adds a value to list the first time the list is created. If <value> is a collection, then it is merged with the list, otherwise <value> is added to list.**Syntax** − list(<field>) |
| 4 | **difference():**Works as aggregate or inline. If only one argument is passed then aggregates, otherwise executes, and returns the DIFFERENCE between the collections received as parameters.**Syntax** − difference(<field> [,<field-n>]*) |
| 5 | **first():**Retrieves only the first item of multi-value fields (arrays, collections and maps). For non-multi-value types just returns the value.**Syntax** − first(<field>) |
| 6 | **intersect():**Works as aggregate or inline. If only one argument is passed then aggregates, otherwise executes, and returns, the INTERACTION of the collections received as parameters.**Syntax** − intersect(<field> [,<field-n>]*) |
| 7 | **distinct():**Retrieves only unique data entries depending on the field you have specified as argument. The main difference compared to standard SQL DISTINCT is that with OrientDB, a function with parenthesis and only one field can be specified.**Syntax** − distinct(<field>) |
| 8 | **expand():**This function has two meanings− 
*   When used on a collection field, it unwinds the collection in the field and uses it as result.

*   When used on a link (RID) field, it expands the document pointed by that link.

**Syntax** − expand(<field>) |
| 9 | **unionall():**Works as aggregate or inline. If only one argument is passed then aggregates, otherwise executes and returns a UNION of all the collections received as parameters. Also works with no collection values.**Syntax** − unionall(<field> [,<field-n>]*) |
| 10 | **flatten():**Extracts the collection in the field and uses it as result. It is deprecated, use expand() instead.**Syntax** − flatten(<field>) |
| 11 | **last():**Retrieves only the last item of multi-value fields (arrays, collections and maps). For non-multi-value types just returns the value.**Syntax** − last(<field>) |
| 12 | **symmetricDifference():**Works as aggregate or inline. If only one argument is passed then aggregates, otherwise executes, and returns, the SYMMETRIC DIFFERENCE between the collections received as parameters.**Syntax** − symmetricDifference(<field> [,<field-n>]*) |**  **使用以下查询尝试一些集合函数。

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
---+----------+-------+---------------------------

```

## 其他功能

 **| Sr.No. | Function Name & Description |
| 1 | **date():**Returns a date formatting a string. <date-as-string> is the date in string format, and <format> is the date format following these rules.**Syntax** − date( <date-as-string> [<format>] [,<timezone>] ) |
| 2 | **sysdate():**Returns the current date and time.**Syntax** − sysdate( [<format>] [,<timezone>] ) |
| 3 | **format():**Formats a value using the String.format() conventions.**Syntax** − format( <format> [,<arg1> ](,<arg-n>]*.md) |
| 4 | **distance():**Returns the distance between two points in the globe using the Haversine algorithm. Coordinates must be degrees.**Syntax** − distance( <x-field>, <y-field>, <x-value>, <y-value> ) |
| 5 | **ifnull():**Returns the passed field/value (or optional parameter return_value_if_not_null). If field/value is not null, it returns return_value_if_null.**Syntax** − ifnull(<field&#124;value>, <return_value_if_null> [,<return_value_if_not_null>](,<field&.md#124;value>]*) |
| 6 | **coalesce():**Returns the first field/value not null parameter. If no field/value is not null, returns null.**Syntax** − coalesce(<field&#124;value> [, <field-n&#124;value-n>]*) |
| 7 | **uuid():**Generates a UUID as a 128-bits value using the Leach-Salz variant.**Syntax** − uuid() |
| 8 | **if():**Evaluates a condition (first parameters) and returns the second parameter if the condition is true, the third one otherwise.**Syntax** − if(<expression>, <result-if-true>, <result-if-false>) |**  **使用以下查询尝试一些杂项函数。

执行以下查询以了解如何执行 if 表达式。

```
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

```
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

通过充分利用该功能，您可以轻松操作OrientDB数据。********