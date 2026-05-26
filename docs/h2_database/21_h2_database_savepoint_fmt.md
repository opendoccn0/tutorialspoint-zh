# H2 数据库 - 保存点

* * *

`SAVEPOINT`是用于临时保存事务的命令。最好在事务中维护保存点，因为这有助于在必要时将事务回滚到相应的保存点。

## 句法

以下是`Savepoint`命令的通用语法。

```
SAVEPOINT savepointName

```

## 例子

在此示例中，我们将使用以下命令创建一个名为`Half_Done`的保存点。

```
SAVEPOINT Half_Done;

```

上述命令产生以下输出。

```
Savepoint created

```