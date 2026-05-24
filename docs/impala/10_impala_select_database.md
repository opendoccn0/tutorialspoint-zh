# Impala - 选择数据库

* * *

连接到 Impala 后，需要从可用数据库中选择一个。**Impala的USE DATABASE语句**用于将当前会话切换到另一个数据库。

## 句法

**以下是USE**语句的语法。

```
USE db_name;

```

## 例子

**以下是USE 语句**的示例。首先，让我们创建一个名为**sample_database的**数据库，如下所示。

```
> CREATE DATABASE IF NOT EXISTS sample_database;

```

这将创建一个新数据库并为您提供以下输出。

```
Query: create DATABASE IF NOT EXISTS my_db2

Fetched 0 row(s) in 2.73s

```

**如果使用SHOW DATABASES**语句验证数据库列表，您可以观察其中新创建的数据库的名称。

```
> SHOW DATABASES;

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

**现在，让我们使用USE**语句将会话切换到新创建的数据库 (sample_database)，如下所示。

```
> USE sample_database;

```

这会将当前上下文更改为sample_database并显示一条消息，如下所示。

```
Query: use sample_database

```

## 使用 Hue 浏览器选择数据库

**在 Impala查询编辑器**的左侧，您将找到一个下拉菜单，如下图所示。

![选择数据库](img/4a308fd1cc86a0a6688cea5be4a83604.png)

如果单击下拉菜单，您将找到 Impala 中所有数据库的列表，如下所示。

![选择数据库下拉列表](img/97c5a51c058adc7b8f7330a303e5466e.png)

只需选择需要将当前上下文更改为的数据库即可。