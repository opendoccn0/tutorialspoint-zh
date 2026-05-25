# MongoDB - 创建数据库

* * *

在本章中，我们将了解如何在 MongoDB 中创建数据库。

## 使用命令

MongoDB**使用 DATABASE_NAME**用于创建数据库。如果数据库不存在，该命令将创建一个新数据库，否则将返回现有数据库。

### 句法

**use DATABASE**语句的基本语法如下 -

```
use DATABASE_NAME

```

### 例子

**如果您想使用名为<mydb>**的数据库，则**use DATABASE**语句如下 -

```
>use mydb
switched to db mydb

```

要检查当前选择的数据库，请使用命令**db**

```
>db
mydb

```

如果您想检查数据库列表，请使用命令**show dbs**。

```
>show dbs
local     0.78125GB
test      0.23012GB

```

您创建的数据库 (mydb) 未出现在列表中。要显示数据库，您需要在其中插入至少一个文档。

```
>db.movie.insert({"name":"tutorials point"})
>show dbs
local      0.78125GB
mydb       0.23012GB
test       0.23012GB

```

在 MongoDB 中，默认数据库是 test。如果您没有创建任何数据库，那么集合将存储在测试数据库中。