# H2 数据库 - 截断

* * *

`TRUNCATE` 是用于从表中删除数据的命令。与不带 WHERE 子句的 `DELETE FROM` 不同，此命令无法回滚。该命令在此连接中提交一个打开的事务。

## 句法

以下是 `truncate` 命令的通用语法。

```
TRUNCATE TABLE tableName
```

## 例子

在此示例中，我们将使用以下查询截断名为 `test` 的表。

```
TRUNCATE TABLE test;
```

上述查询产生以下输出。

```
(6) row (s) effected
```