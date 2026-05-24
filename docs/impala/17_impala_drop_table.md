# Impala - 删除一个表

* * *

Impala **drop table**语句用于删除 Impala 中的现有表。该语句还会删除内表的底层HDFS文件

**注意**- 使用此命令时必须小心，因为一旦删除表，表中的所有可用信息也将永远丢失。

## 句法

**以下是DROP TABLE**语句的语法。这里，**IF EXISTS**是一个可选子句。如果我们使用此子句，则仅删除具有给定名称的表（如果该表存在）。否则，不会进行任何操作。

```
DROP table database_name.table_name;

```

如果尝试删除不存在 IF EXISTS 子句的表，则会生成错误。您可以选择指定**database_name**和**table_name**。

## 例子

**让我们首先验证数据库my_db**中的表列表，如下所示。

```
[quickstart.cloudera:21000] > show tables;

Query: show tables 
+------------+ 
| name       | 
+------------+ 
| customers  | 
| employee   | 
| student    | 
+------------+ 
Fetched 3 row(s) in 0.11s

```

从上面的结果可以观察到数据库**my_db**包含3张表

**以下是删除表语句**的示例。在此示例中，我们将从数据库**my_db中删除名为****Student**的表。

 **```
[quickstart.cloudera:21000] > drop table if exists my_db.student;

```

执行上述查询时，将删除具有指定名称的表，并显示以下输出。

```
Query: drop table if exists student

```

### 确认

show **Tables**查询给出 Impala 当前数据库中的表列表。**因此，您可以使用Show Tables**语句验证表是否已删除。

首先，您需要将上下文切换到所需表所在的数据库，如下所示。

```
[quickstart.cloudera:21000] > use my_db; 
Query: use my_db

```

**然后，如果您使用show rows**查询获取表列表，您可以观察到名为**Student**的表不在列表中。

```
[quickstart.cloudera:21000] > show tables; 

Query: show tables 
+-----------+ 
| name      | 
+-----------+ 
| customers | 
| employee  | 
| student   | 
+-----------+ 
Fetched 3 row(s) in 0.11s

```

## 使用 Hue 浏览器创建数据库

打开 Impala 查询编辑器并在其中输入**drop Table语句。**然后单击执行按钮，如下图所示。

![创建数据库](img/ea6a95cf4fcc25af31b115850ffb0ce9.png)

执行查询后，将光标轻轻移动到下拉菜单的顶部，您将看到一个刷新符号。如果单击刷新符号，数据库列表将被刷新，并且最近所做的更改将应用​​到其中。

![创建数据库下拉列表](img/a5d91719baaf9ddccc5822e63b705074.png)

### 确认

单击编辑器左侧“**数据库”**标题下的**下拉菜单。**在那里你可以看到数据库列表；选择数据库**my_db，**如下所示。

****![创建数据库验证](img/2a95cff190191221ea7066584ce055e2.png)

选择数据库**my_db**后，您可以看到其中的表列表，如下所示。这里你在列表中找不到被删除的表**student ，如下所示。**

![创建数据库 MY DB](img/9545bec13b2b44ddc7e0504e963f253f.png)******