# SQLite - 索引

* * *

索引是数据库搜索引擎可用来加速数据检索的特殊查找表。简单地说，**索引**是指向表中数据的指针。数据库中的索引与书本后面的索引非常相似。

例如，如果您想引用一本书中讨论某个主题的所有页面，您首先引用索引，该索引按字母顺序列出所有主题，然后引用一个或多个特定页码。

索引有助于加快 SELECT 查询和 WHERE 子句的速度，但会减慢 UPDATE 和 INSERT 语句的数据输入速度。可以创建或删除索引，而不会影响数据。

创建索引涉及 CREATE INDEX 语句，该语句允许您命名索引、指定表以及要索引的列或列，以及指示索引是按升序还是降序排列。

索引也可以是唯一的，类似于 UNIQUE 约束，因为索引可以防止有索引的列或列组合中出现重复条目​​。

## 创建索引命令

**以下是CREATE INDEX**的基本语法。

```
CREATE INDEX index_name ON table_name;

```

### 单列索引

单列索引是仅基于表的一个列创建的索引。基本语法如下 -

```
CREATE INDEX index_name
ON table_name (column_name);

```

### 唯一索引

唯一索引不仅用于性能，还用于数据完整性。唯一索引不允许将任何重复值插入到表中。基本语法如下 -

```
CREATE UNIQUE INDEX index_name
on table_name (column_name);

```

### 综合指数

复合索引是表的两列或多列上的索引。基本语法如下 -

```
CREATE INDEX index_name
on table_name (column1, column2);

```

无论是创建单列索引还是复合索引，请考虑在查询的 WHERE 子句中经常使用的列作为过滤条件。

如果仅使用一列，则应选择单列索引。如果 WHERE 子句中经常使用两个或多个列作为过滤器，则复合索引将是最佳选择。

### 隐式索引

隐式索引是在创建对象时由数据库服务器自动创建的索引。系统会自动为主键约束和唯一约束创建索引。

**例子**

[以下是我们将在COMPANY](/sqlite/company.sql)表中为工资列创建索引的示例-

```
sqlite> CREATE INDEX salary_index ON COMPANY (salary);

```

**现在，让我们使用.indices**命令列出 COMPANY 表中可用的所有索引，如下所示 -

```
sqlite> .indices COMPANY

```

这将产生以下结果，其中*sqlite_autoindex_COMPANY_1*是在创建表本身时创建的隐式索引。

```
salary_index
sqlite_autoindex_COMPANY_1

```

您可以列出数据库范围内的所有索引，如下所示 -

```
sqlite> SELECT * FROM sqlite_master WHERE type = 'index';

```

## DROP INDEX 命令

**可以使用 SQLite DROP**命令删除索引。删除索引时应小心，因为性能可能会降低或提高。

以下是基本语法如下 -

```
DROP INDEX index_name;

```

您可以使用以下语句删除以前创建的索引。

```
sqlite> DROP INDEX salary_index;

```

### 什么时候应该避免使用索引？

尽管索引旨在增强数据库的性能，但有时应该避免使用索引。以下指南指出何时应重新考虑索引的使用。

索引不应用于 -

*   小桌子。
*   频繁、大批量更新或插入操作的表。
*   包含大量 NULL 值的列。
*   经常操作的列。