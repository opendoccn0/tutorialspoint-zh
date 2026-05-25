# OrientDB - 删除边

* * *

**删除边**命令用于删除数据库。这相当于删除命令，此外还通过从“in”和“out”顶点属性中删除对边的所有交叉引用来检查和维护顶点的一致性。

以下语句是删除边缘命令的基本语法。

```
DELETE EDGE  
   ( <rid> 
      | 
      [<rid> (, <rid>)*] 
      | 
      ( [ FROM (<rid> | <select_statement> ) ] [ TO ( <rid> | <select_statement> ) ] ) 
      | 
      [<class>]  
   ( 
      [WHERE <conditions>] 
      [LIMIT <MaxRecords>]  
      [BATCH <batch-size>]
   ))

```

以下是有关上述语法中的选项的详细信息。

**FROM** - 定义要删除的边的起点顶点。

**To** - 定义要删除的边的终点顶点。

**WHERE** - 定义过滤条件。

**LIMIT** - 定义要删除的最大边数。

**BATCH** - 定义操作的块大小。

## 例子

尝试以下示例来了解如何删除边。

执行以下查询删除两个顶点之间的边（#11:2、#11:10）。但两个顶点之间可能存在一条或多条边。这样我们就可以使用日期属性来实现正确的功能。**此查询将删除在“ 2015-01-15** ”及以后创建的边。

```
orientdb {db = demo}> DELETE EDGE FROM #11:2 TO #11:10 WHERE date >= "2012-01-15" 

```

如果上述查询执行成功，您将得到以下输出。

```
Delete record(s) '2' in 0.00200 sec(s)

```

执行以下查询删除从顶点“#11:5”开始到顶点“#11:10”且与“class = Customer”相关的边。

```
orientdb {db = demo}> DELETE EDGE FROM #11:5 TO #11:10 WHERE @class = 'Customer' 

```

如果上述查询执行成功，您将得到以下输出。

```
Delete record(s) '2' in 0.00200 sec(s)

```