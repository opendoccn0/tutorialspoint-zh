# OrientDB - 创建顶点

* * *

OrientDB数据库不仅是文档数据库，也是图数据库。使用Vertex和Edge等新概念以图的形式存储数据。它在顶点上应用多态性。Vertex 的基类是 V。

在本章中，您可以学习如何创建顶点来存储图数据。

以下语句是创建顶点命令的基本语法。

```
CREATE VERTEX [<class>] [CLUSTER <cluster>] [SET <field> = <expression>[,]*]

```

以下是有关上述语法中的选项的详细信息。

**<class>** - 定义顶点所属的类。

**<cluster>** - 定义存储顶点的簇。

**<field>** - 定义要设置的字段。

**<表达式>** - 定义为字段设置的表达式。

## 例子

尝试以下示例来了解如何创建顶点。

执行以下查询以在基类 V 上创建一个没有“名称”的顶点。

```
orientdb> CREATE VERTEX

```

如果上述查询执行成功，您将得到以下输出。

```
Created vertex 'V#9:0 v1' in 0.118000 sec(s)

```

执行以下查询创建一个名为 v1 的新顶点类，然后在该类中创建顶点。

```
orientdb> CREATE CLASS V1 EXTENDS V 
orientdb> CREATE VERTEX V1

```

如果上述查询执行成功，您将得到以下输出。

```
Created vertex 'V1#14:0 v1' in 0.004000 sec(s)

```

执行以下查询来创建名为 v1 的类的新顶点，定义其属性，例如品牌 = 'Maruti' 和名称 = 'Swift'。

```
orientdb> CREATE VERTEX V1 SET brand = 'maruti', name = 'swift'

```

如果上述查询执行成功，您将得到以下输出。

```
Created vertex 'V1#14:1{brand:maruti,name:swift} v1' in 0.004000 sec(s) 

```