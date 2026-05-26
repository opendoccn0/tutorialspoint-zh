# Impala - 改变视图

`Impala` 的 `ALTER VIEW` 语句用于更改视图。使用此语句，您可以更改视图的名称、更改数据库以及与其关联的查询。

由于视图是一个逻辑构造，因此 `ALTER VIEW` 查询不会影响任何物理数据。

## 句法

以下是 `ALTER VIEW` 语句的语法：

```sql
ALTER VIEW 数据库名称.视图名称 as Select 语句
```

## 例子

例如，假设我们在 `Impala` 的 `my_db` 数据库中有一个名为 `customers_view` 的视图，其中包含以下内容。

```sql
+----------+-----+ 
| name     | age | 
+----------+-----+ 
| Komal    | 22  | 
| Khilan   | 25  | 
| Ramesh   | 32  | 
| Hardik   | 27  | 
| Chaitali | 25  | 
| kaushik  | 23  | 
+----------+-----+
```

以下是 `ALTER VIEW` 语句的示例。在此示例中，我们将列 `id`、`name` 和 `salary`（而不是 `name` 和 `age`）包含到 `customers_view` 中。

```sql
[quickstart.cloudera:21000] > Alter view customers_view as select id, name, 
salary from customers;
```

执行上述查询时，`Impala` 对 `customers_view` 进行指定的更改，并显示以下消息。

```sql
Query: alter view customers_view as select id, name, salary from customers
```

## 确认

您可以使用 `SELECT` 语句验证名为 `customers_view` 的视图的内容，如下所示。

```sql
[quickstart.cloudera:21000] > select * from customers_view;
Query: select * from customers_view
```

这将产生以下结果。

```sql
+----+----------+--------+ 
| id | name     | salary | 
+----+----------+--------+
| 3  | kaushik  | 30000  | 
| 2  | Khilan   | 15000  | 
| 5  | Hardik   | 40000  | 
| 6  | Komal    | 32000  | 
| 1  | Ramesh   | 20000  | 
| 4  | Chaitali | 35000  | 
+----+----------+--------+ 
Fetched 6 row(s) in 0.69s
```

## 使用色调改变视图

打开 `Impala` 查询编辑器，选择上下文 `my_db`，然后在其中键入 `ALTER VIEW` 语句，然后单击执行按钮，如以下屏幕截图所示。

![改变视图](img/ba8011d661b8fe99fa6983270db38f48.png)

执行查询后，名为 `sample` 的视图将发生相应更改。