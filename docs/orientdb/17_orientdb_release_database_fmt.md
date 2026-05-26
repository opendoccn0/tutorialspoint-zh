# `OrientDB` - 发布数据库

---

在本章中，您可以学习如何通过`OrientDB`命令行将数据库从冻结状态释放。

以下语句是 `RELEASE DATABASE` 命令的基本语法。

```
RELEASE DATABASE
```

`注意`- 仅在连接到处于冻结状态的特定数据库后才能使用此命令。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为`demo`的相同数据库。我们将释放上一章中冻结的数据库。

您可以使用以下命令来释放数据库。

```
Orientdb {db = demo}> RELEASE DATABASE
```

如果成功执行，您将得到以下输出。

```
Database 'demo' was release successfully
```