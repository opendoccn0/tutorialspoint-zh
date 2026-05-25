# OrientDB - 导入数据库

* * *

每当要导入数据库时​​，都必须使用由export命令生成的JSON格式的导出文件。

在本章中，您可以学习如何从 OrientDB 命令行导入数据库。

以下语句是导入数据库命令的基本语法。

```
IMPORT DATABASE <input file> 

```

**注意**- 仅在连接到特定数据库后才能使用此命令。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。您可以使用以下命令将数据库导入到名为“export-demo.gz”的文件中。

```
orientdb {db = demo}> IMPORT DATABASE ./export-demo.export.gz

```

如果成功执行，您将获得以下输出以及成功通知。

```
Database import completed in 11612ms

```