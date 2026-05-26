# H2 数据库 - 创建

`CREATE` 是一个通用 SQL 命令，用于在 H2 数据库服务器中创建表、模式、序列、视图和用户。

## 创建表

`Create Table` 是用于在当前数据库中创建用户定义表的命令。

### 句法

以下是创建表命令的通用语法。

```
CREATE [ CACHED | MEMORY ] [ TEMP | [ GLOBAL | LOCAL ] TEMPORARY ] 
TABLE [ IF NOT EXISTS ] name 
[ ( { columnDefinition | constraint } [,...] ) ] 
[ ENGINE tableEngineName [ WITH tableEngineParamName [,...] ] ] 
[ NOT PERSISTENT ] [ TRANSACTIONAL ] 
[ AS select ] 
```

通过使用 `Create Table` 命令的通用语法，我们可以创建不同类型的表，例如缓存表、内存表和临时表。以下是描述给定语法中不同子句的列表。

*   `CACHED` - 缓存表是常规表的默认类型。这意味着行数不受主存储器的限制。
*   `MEMORY` - 内存表是临时表的默认类型。这意味着内存表不应变得太大，并且索引数据保存在主内存中。
*   `TEMPORARY` - 关闭或打开数据库时删除临时表。基本上，临时表有两种类型 -
    *   `GLOBAL` 类型 - 所有连接均可访问。
    *   `LOCAL` 类型 - 当前连接可访问。
    临时表的默认类型是全局类型。临时表的索引保存在主内存中，除非临时表是使用 `CREATE CACHED TABLE` 创建的。
*   `ENGINE` - 仅当使用自定义表实现时才需要 `ENGINE` 选项。
*   `NOT PERSISTENT` - 它是一个修饰符，用于将完整的表数据保留在内存中，并且当数据库关闭时所有行都会丢失。
*   `TRANSACTIONAL` - 这是提交打开事务的关键字，此命令仅支持临时表。

### 例子

在此示例中，让我们使用以下给定数据创建一个名为 `tutorials_tbl` 的表。

| 先生编号 | 列名称 | 数据类型 |
| :--- | :--- | :--- |
| 1 | ID | INT |
| 2 | 标题 | varchar(50) |
| 3 | 作者 | 可变字符型(20) |
| 4 | 提交日期 | 日期 |

以下查询用于创建表 `tutorials_tbl` 以及给定的列数据。

```
CREATE TABLE tutorials_tbl ( 
   id INT NOT NULL, 
   title VARCHAR(50) NOT NULL, 
   author VARCHAR(20) NOT NULL, 
   submission_date DATE 
);
```

上述查询产生以下输出。

```
(0) rows effected 
```

## 创建架构

`Create Schema` 是一个用于在特定授权下（当前注册用户下）创建依赖于用户的模式的命令。

### 句法

以下是创建架构命令的通用语法。

```
CREATE SCHEMA [ IF NOT EXISTS ] name [ AUTHORIZATION ownerUserName ] 
```

在上述通用语法中，`AUTHORIZATION` 是用于提供相应用户名的关键字。该命令是可选的，这意味着如果我们不提供用户名，那么它将考虑当前用户。执行该命令的用户必须具有管理员权限以及所有者。

该命令在此连接中提交一个打开的事务。

### 例子

在此示例中，让我们使用以下命令在 `SA` 用户下创建一个名为 `test_schema` 的模式。

```
CREATE SCHEMA test_schema AUTHORIZATION sa; 
```

上述命令产生以下输出。

```
(0) rows effected 
```

## 创建序列

序列是一个概念，用于通过遵循 id 或任何随机列值的序列来生成数字。

### 句法

以下是创建序列命令的通用语法。

```
CREATE SEQUENCE [ IF NOT EXISTS ] newSequenceName [ START WITH long ] 
[ INCREMENT BY long ] 
[ MINVALUE long | NOMINVALUE | NO MINVALUE ] 
[ MAXVALUE long | NOMAXVALUE | NO MAXVALUE ] 
[ CYCLE long | NOCYCLE | NO CYCLE ] 
[ CACHE long | NOCACHE | NO CACHE ] 
```

此通用语法用于创建序列。序列的数据类型是 `BIGINT`。在此序列中，即使事务回滚，值也永远不会重复使用。

### 例子

在此示例中，让我们使用以下查询创建一个名为 `SEQ_ID` 的序列。

```
CREATE SEQUENCE SEQ_ID; 
```

上述查询产生以下输出。

```
(0) rows effected 
```