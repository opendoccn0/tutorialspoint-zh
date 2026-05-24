# Impala - 删除数据库

* * *

**Impala 的DROP DATABASE 语句**用于从 Impala 中删除数据库。在删除数据库之前，建议删除其中的所有表。

## 句法

**以下是DROP DATABASE**语句的语法。

```
DROP (DATABASE|SCHEMA) [IF EXISTS] database_name [RESTRICT | 
CASCADE] [LOCATION hdfs_path];

```

这里，**IF EXISTS**是一个可选子句。如果我们在给定名称的数据库存在时使用此子句，那么它将被删除。如果不存在具有给定名称的现有数据库，则不执行任何操作。

## 例子

**以下是DROP DATABASE**语句的示例。假设您在 Impala 中有一个名为**example_database 的**数据库。

**而且，如果您使用SHOW DATABASES**语句验证数据库列表，您将观察其中的名称。

```
[quickstart.cloudera:21000] > SHOW DATABASES;

Query: show DATABASES
+-----------------------+ 
| name                  | 
+-----------------------+ 
| _impala_builtins      | 
| default               | 
| my_db                 | 
| sample_database       | 
+-----------------------+ 
Fetched 4 row(s) in 0.11s

```

**现在，您可以使用DROP DATABASE 语句**删除该数据库，如下所示。

```
 < DROP DATABASE IF EXISTS sample_database;

```

这将删除指定的数据库并给出以下输出。

```
Query: drop DATABASE IF EXISTS sample_database;

```

### 确认

**您可以使用SHOW DATABASES**语句验证给定数据库是否已删除。**在这里您可以观察到名为sample_database**的数据库已从数据库列表中删除。

```
[quickstart.cloudera:21000] > SHOW DATABASES;

Query: show DATABASES 
+----------------------+ 
| name                 | 
+----------------------+ 
| _impala_builtins     | 
| default              | 
| my_db                | 
+----------------------+ 
Fetched 3 row(s) in 0.10s 
[quickstart.cloudera:21000] >

```

## 级联

一般来说，删除数据库需要手动删除其中的所有表。如果使用级联，Impala 会在删除指定数据库之前先删除该数据库中的表。

### 例子

假设Impala中有一个名为**sample**的数据库，它包含两个表，即**student**和**test**。如果您尝试直接删除此数据库，您将收到如下所示的错误。

```
[quickstart.cloudera:21000] > DROP database sample;
Query: drop database sample 
ERROR: 
ImpalaRuntimeException: Error making 'dropDatabase' RPC to Hive Metastore: 
CAUSED BY: InvalidOperationException: Database sample is not empty. One or more 
tables exist.

```

使用**cascade**，您可以直接删除该数据库（无需手动删除其内容），如下所示。

```
[quickstart.cloudera:21000] > DROP database sample cascade; 
Query: drop database sample cascade

```

**注意**- 您无法删除 Impala 中的“**当前数据库**”。因此，在删除数据库之前，您需要确保当前上下文设置为除要删除的数据库之外的数据库。

## 使用 Hue 浏览器删除数据库

打开 Impala 查询编辑器并在其中键入**DELETE DATABASE**语句，然后单击执行按钮，如下所示。假设有三个数据库，即**my_db、my_database**和**sample_database**以及默认数据库。这里我们删除名为 my_database 的数据库。

![删除数据库](img/cab7526929f9310fcc496523bb42cea0.png)

执行查询后，将光标轻轻移动到下拉菜单的顶部。然后，您会发现一个刷新符号，如下面的屏幕截图所示。如果单击刷新符号，数据库列表将被刷新，并且最近所做的更改将应用​​到其中。

![数据库列表](img/d9749e409be3260707370901b8a7f201.png)

### 确认

单击编辑器左侧“**数据库”**标题下的**下拉菜单。**在那里，您可以看到系统中的数据库列表。在这里您可以观察新创建的数据库**my_db**，如下所示。

****![落下](img/7e87906f37507054b54a778f946277f5.png)

如果仔细观察，可以看到列表中只有一个数据库，即**my_db和默认数据库。******