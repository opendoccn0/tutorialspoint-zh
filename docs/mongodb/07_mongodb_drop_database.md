# MongoDB - 删除数据库

* * *

在本章中，我们将了解如何使用 MongoDB 命令删除数据库。

## dropDatabase() 方法

MongoDB **db.dropDatabase()**命令用于删除现有数据库。

### 句法

**dropDatabase()**命令的基本语法如下 -

```
db.dropDatabase()

```

这将删除选定的数据库。如果您没有选择任何数据库，那么它将删除默认的“test”数据库。

### 例子

首先，使用命令**show dbs**检查可用数据库的列表。

```
>show dbs
local      0.78125GB
mydb       0.23012GB
test       0.23012GB
>

```

如果您想删除新数据库**<mydb>**，则**dropDatabase()**命令如下 -

```
>use mydb
switched to db mydb
>db.dropDatabase()
>{ "dropped" : "mydb", "ok" : 1 }
>

```

现在检查数据库列表。

```
>show dbs
local      0.78125GB
test       0.23012GB
>

```