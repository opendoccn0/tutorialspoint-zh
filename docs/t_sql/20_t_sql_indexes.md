# T-SQL - 索引

* * *

**索引**是数据库搜索引擎可用来加速数据检索的特殊查找表。简单地说，**索引**是指向表中数据的指针。数据库中的索引与书末的索引非常相似。

例如，如果您想引用一本书中讨论某个主题的所有页面，您首先引用索引，该索引按字母顺序列出所有主题，然后引用一个或多个特定页码。

索引有助于加快 SELECT 查询和 WHERE 子句的速度，但会减慢 UPDATE 和 INSERT 语句的数据输入速度。可以创建或删除索引，而不会影响数据。

创建索引涉及 CREATE INDEX 语句，该语句允许您命名索引、指定表以及要索引的列或列，以及指示索引是按升序还是降序排列。

索引也可以是唯一的，类似于 UNIQUE 约束，因为索引可以防止有索引的列或列组合中出现重复条目​​。

## 创建索引命令

以下是 CREATE INDEX 的基本语法。

### 句法

```
CREATE INDEX index_name ON table_name

```

### 单列索引

单列索引是仅基于表的一个列创建的索引。以下是基本语法。

### 句法

```
CREATE INDEX index_name 
ON table_name (column_name)

```

### 例子

```
CREATE INDEX singlecolumnindex 
ON customers (ID)

```

### 唯一索引

唯一索引不仅用于性能，还用于数据完整性。唯一索引不允许将任何重复值插入到表中。以下是基本语法。

### 句法

```
CREATE UNIQUE INDEX index_name 
on table_name (column_name)

```

### 例子

```
CREATE UNIQUE INDEX uniqueindex 
on customers (NAME)

```

### 综合指数

复合索引是表的两列或多列上的索引。以下是基本语法。

### 句法

```
CREATE INDEX index_name on table_name (column1, column2) 

```

### 例子

```
CREATE INDEX compositeindex 
on customers (NAME, ID)

```

无论是创建单列索引还是复合索引，请考虑在查询的 WHERE 子句中经常使用的列作为过滤条件。

如果仅使用一列，则应选择单列索引。如果 WHERE 子句中经常使用两个或多个列作为过滤器，则复合索引将是最佳选择。

### 隐式索引

隐式索引是在创建对象时由数据库服务器自动创建的索引。系统会自动为主键约束和唯一约束创建索引。

## 删除索引命令

可以使用 MS SQL SERVER DROP 命令删除索引。删除索引时应小心，因为性能可能会降低或提高。

### 句法

以下是基本语法。

```
DROP INDEX tablename.index_name

```

### 何时避免使用索引？

尽管索引旨在增强数据库的性能，但有时应该避免使用索引。以下指南表明何时应重新考虑索引的使用 -

*   索引不应该用在小表上。

*   频繁、大批量更新或插入操作的表不应建立索引。

*   不应在包含大量 NULL 值的列上使用索引。

*   不应该对经常操作的列建立索引。