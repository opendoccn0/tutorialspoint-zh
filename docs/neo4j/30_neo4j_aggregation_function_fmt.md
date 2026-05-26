# Neo4j - 聚合函数

与 SQL 一样，Neo4j CQL 提供了一些在 `RETURN` 子句中使用的聚合函数。它类似于 SQL 中的 `GROUP BY` 子句。

我们可以在 `MATCH` 命令中使用这个 `RETURN` + 聚合函数来处理一组节点并返回一些聚合值。

## 聚合函数列表

以下是 Neo4j 中的聚合函数列表。

```
| 先生编号 | 功能说明 |
| 1 | [数数](/neo4j/aggregation_count.htm)它返回 `MATCH` 命令返回的行数。 |
| 2 | [最大限度](/neo4j/aggregation_max.htm)它返回 `MATCH` 命令返回的一组行中的最大值。 |
| 3 | [最小](/neo4j/aggregation_min.htm)它返回 `MATCH` 命令返回的一组行中的最小值。 |
| 4 | [和](/neo4j/aggregation_sum.htm)它返回 `MATCH` 命令返回的所有行的总和值。 |
| 5 | [平均电压](/neo4j/aggregation_avg.htm)它返回 `MATCH` 命令返回的所有行的平均值。 |
```