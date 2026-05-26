# PostgreSQL - 视图

***

视图是伪表。也就是说，它们不是真正的桌子；而是真正的桌子。尽管如此，对于 `SELECT` 来说，还是显示为普通表。视图可以表示真实表的子集，从普通表中选择某些列或某些行。视图甚至可以表示连接表。由于视图被分配了单独的权限，因此您可以使用它们来限制表访问，以便用户只能看到表的特定行或列。

视图可以包含表的所有行或一个或多个表中的选定行。视图可以从一个或多个表创建，这取决于创建视图时编写的 PostgreSQL 查询。

视图是一种虚拟表，允许用户执行以下操作 -

*   以用户或用户类别认为自然或直观的方式构建数据。
*   限制对数据的访问，使用户只能看到有限的数据而不是完整的表。
*   汇总来自各个表的数据，可用于生成报告。

由于视图不是普通表，因此您可能无法在视图上执行 `DELETE`、`INSERT` 或 `UPDATE` 语句。但是，您可以创建规则来纠正在视图上使用 `DELETE`、`INSERT` 或 `UPDATE` 的问题。

## 创建视图

PostgreSQL 视图是使用 `CREATE VIEW` 语句创建的。PostgreSQL 视图可以从单个表、多个表或另一个视图创建。

基本的 `CREATE VIEW` 语法如下 -

```sql
CREATE [TEMP | TEMPORARY] VIEW view_name AS
SELECT column1, column2.....
FROM table_name
WHERE [condition];
```

您可以在 `SELECT` 语句中包含多个表，其方式与在普通 PostgreSQL `SELECT` 查询中使用它们非常相似。如果存在可选的 `TEMP` 或 `TEMPORARY` 关键字，则视图将在临时空间中创建。临时视图会在当前会话结束时自动删除。

### 例子

考虑一下，[`COMPANY`](/postgresql/company.sql)表有以下记录 -

```sql
 id | name  | age | address    | salary
----+-------+-----+------------+--------
  1 | Paul  |  32 | California |  20000
  2 | Allen |  25 | Texas      |  15000
  3 | Teddy |  23 | Norway     |  20000
  4 | Mark  |  25 | Rich-Mond  |  65000
  5 | David |  27 | Texas      |  85000
  6 | Kim   |  22 | South-Hall |  45000
  7 | James |  24 | Houston    |  10000
```

现在，以下是从 `COMPANY` 表创建视图的示例。该视图将用于仅包含 `COMPANY` 表中的几列 -

```sql
testdb=# CREATE VIEW COMPANY_VIEW AS
SELECT ID, NAME, AGE
FROM  COMPANY;
```

现在，您可以以与查询实际表类似的方式查询 `COMPANY_VIEW`。以下是示例 -

```sql
testdb=# SELECT * FROM COMPANY_VIEW;
```

这将产生以下结果 -

```sql
 id | name  | age
----+-------+-----
  1 | Paul  |  32
  2 | Allen |  25
  3 | Teddy |  23
  4 | Mark  |  25
  5 | David |  27
  6 | Kim   |  22
  7 | James |  24
(7 rows)
```

## 观看次数下降

要删除视图，只需将 `DROP VIEW` 语句与 `view_name` 结合使用即可。基本的 `DROP VIEW` 语法如下 -

```sql
testdb=# DROP VIEW view_name;
```

以下命令将删除我们在上一节中创建的 `COMPANY_VIEW` 视图 -

```sql
testdb=# DROP VIEW COMPANY_VIEW;
```