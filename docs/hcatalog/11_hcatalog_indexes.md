# HCatalog - 索引

* * *

## 创建索引

索引只不过是表中特定列上的指针。创建索引意味着在表的特定列上创建指针。其语法如下 -

```
CREATE INDEX index_name
ON TABLE base_table_name (col_name, ...)
AS 'index.handler.class.name'
[WITH DEFERRED REBUILD]
[IDXPROPERTIES (property_name = property_value, ...)]
[IN TABLE index_table_name]
[PARTITIONED BY (col_name, ...)][
   [ ROW FORMAT ...] STORED AS ...
   | STORED BY ...
]
[LOCATION hdfs_path]
[TBLPROPERTIES (...)]

```

### 例子

让我们举个例子来理解索引的概念。使用我们之前使用的相同**员工**表，其中包含字段 Id、Name、Salary、Designation 和 Dept。在**员工**表的**工资列上创建一个名为****index_salary**的索引。

 ****以下查询创建一个索引 -

```
./hcat –e "CREATE INDEX inedx_salary ON TABLE employee(salary)
AS 'org.apache.hadoop.hive.ql.index.compact.CompactIndexHandler';"

```

**它是指向工资**列的指针。如果列被修改，则使用索引值存储更改。

## 删除索引

以下语法用于删除索引 -

```
DROP INDEX <index_name> ON <table_name>

```

以下查询删除索引index_salary -

```
./hcat –e "DROP INDEX index_salary ON employee;"

```****