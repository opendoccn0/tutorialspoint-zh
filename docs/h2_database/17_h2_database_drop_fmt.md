# H2 数据库 - 掉落

DROP 是取自通用 SQL 语法的命令。该命令用于从内存中删除数据库组件及其结构。我们将在本章中讨论 Drop 命令的不同场景。

## 掉落表

Drop Table 是删除相应表及其结构的命令。

### 句法

以下是删除表命令的通用语法。

```sql
DROP TABLE [ IF EXISTS ] tableName [,...] [ RESTRICT | CASCADE ]
```

如果我们使用 `RESTRICT` 并且存在具有依赖视图的表，该命令将会失败。当我们使用 `CASCADE` 关键字时，所有依赖视图都会被删除。

### 例子

在此示例中，我们将使用以下查询删除名为 `test` 的表。

```sql
DROP TABLE test;
```

上述查询产生以下输出。

```
(6) row (s) effected 
```

## 删除架构

删除架构是从数据库服务器删除相应架构的命令。它在当前模式下不起作用。

### 句法

```sql
DROP SCHEMA [ IF EXISTS ] schemaName 
```

### 例子

在此示例中，我们将使用以下查询删除名为 `test_schema` 的模式。

```sql
DROP SCHEMA TEST_SCHEMA; 
```

上述查询产生以下输出。

```
(0) row(s) effected
```

## 掉落顺序

删除序列是用于从表结构中删除序列的命令。

### 句法

以下是“删除序列”命令的通用语法。

```sql
DROP SEQUENCE [ IF EXISTS ] sequenceName
```

该命令在此连接中提交一个打开的事务。

### 例子

在此示例中，我们将删除一个名为 `sequence_id` 的序列。以下是命令。

```sql
DROP SEQUENCE sequence_id;
```

上述命令产生以下输出。

```
(0) row (s) effected 
```

## 下拉视图

Drop View 是用于删除现有视图的命令。如果使用 `CASCADE` 子句，所有依赖视图也会被删除。

### 句法

以下是 Drop View 命令的通用语法。

```sql
DROP VIEW [ IF EXISTS ] viewName [ RESTRICT | CASCADE ]
```

### 例子

在此示例中，我们将使用以下查询删除名为 `example_view` 的视图。

```sql
DROP VIEW sample_view;
```

上述查询产生以下输出。

```
(0) row (s) effected 
```