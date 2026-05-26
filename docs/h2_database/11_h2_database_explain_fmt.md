# H2 数据库 - 解释

`EXPLAIN` 命令显示语句的执行计划。当我们使用 `EXPLAIN ANALYZE` 命令执行语句时，查询计划将包括每个表的实际行扫描计数。

## 句法

以下是 `EXPLAIN` 命令的通用语法。

```
EXPLAIN { [ PLAN FOR ] | ANALYZE } { select | insert | update | delete | merge}
```

除了这个语法之外，我们还可以使用 `select`、`insert`、`delete` 和 `merge`。

## 例子

此示例说明 ID 为 1 的客户的查询计划详细信息。

```
EXPLAIN SELECT * FROM CUSTOMER WHERE ID = 1;
```

上面的命令产生以下输出 -

![解释输出](img/f76a9ef5fbd75ab2cefe2b45e4734e35.png)