# OrientDB - 删除属性

* * *

**删除属性**命令从架构中删除属性。它不会从记录中删除属性值，它只是更改架构。

以下语句是 Drop Property 命令的基本语法。

```
DROP PROPERTY <class>.<property> [FORCE] 

```

以下是有关上述语法中的选项的详细信息。

**<class>** - 定义属性所在的类。

**<property>** - 定义要删除的属性。

**[强制]** - 如果在属性上定义了一个或多个索引。

## 例子

尝试以下命令从“Customer”类中删除“age”属性。

```
orientdb> DROP PROPERTY Customer.age 

```

如果上述命令执行成功，您将得到以下输出。

```
Property dropped successfully 

```