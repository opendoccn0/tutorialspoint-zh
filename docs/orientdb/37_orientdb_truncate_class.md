# OrientDB - 截断类

* * *

**截断类**将删除定义为类一部分的簇的所有记录。在OrientDB中，每个类都有一个具有相同名称的关联集群。如果您还想从类层次结构中删除所有记录，则需要使用 POLYMORPHIC 关键字。

以下语句是 Truncate Class 命令的基本语法。

```
TRUNCATE CLASS <class> [ POLYMORPHIC ] [ UNSAFE ]

```

以下是有关上述语法中的选项的详细信息。

**<class>** - 定义要截断的类。

**POLYMORPHIC** - 定义命令是否也截断层次结构。

**UNSAFE** - 定义命令强制在顶点或边类上截断。

## 例子

以下查询截断类**Profile**。

```
orientdb> TRUNCATE CLASS Profile

```

如果上述查询执行成功，您将得到以下输出。

```
Class truncated successfully 

```