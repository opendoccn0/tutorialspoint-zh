# Impala - 创建视图

* * *

视图只不过是 Impala 查询语言的语句，它以关联的名称存储在数据库中。它是预定义 SQL 查询形式的表的组合。

视图可以包含表的所有行或选定的行。可以从一个或多个表创建视图。视图允许用户 -

*   以用户或用户类别认为自然或直观的方式构建数据。

*   限制对数据的访问，以便用户可以查看并（有时）准确修改他们需要的内容，而不再需要更多内容。

*   汇总可用于生成报告的各种表格的数据。

您可以使用Impala 的**Create View**语句创建视图。

## 句法

以下是创建视图语句的语法。**IF NOT EXISTS**是可选子句。如果我们使用此子句，则仅当指定数据库中不存在具有相同名称的现有表时，才会创建具有给定名称的表。

```
Create View IF NOT EXISTS view_name as Select statement

```

## 例子

例如，假设我们在 Impala 的**my_db**数据库中有一个名为**customers**的表，其中包含以下数据。

 **```
ID  NAME      AGE   ADDRESS     SALARY
--- --------- ----- ----------- --------
1   Ramesh    32    Ahmedabad   20000
2   Khilan    25    Delhi       15000
3   Hardik    27    Bhopal      40000
4   Chaitali  25    Mumbai      35000
5   kaushik   23    Kota        30000
6   Komal     22    MP          32000

```

**以下是创建视图语句**的示例。在此示例中，我们将创建一个视图作为**客户**表，其中包含列、姓名和年龄。

```
[quickstart.cloudera:21000] > CREATE VIEW IF NOT EXISTS customers_view AS 
select name, age from customers;

```

执行上述查询时，将创建一个包含所需列的视图，并显示以下消息。

```
Query: create VIEW IF NOT EXISTS sample AS select * from customers 
Fetched 0 row(s) in 0.33s

```

## 确认

**您可以使用select**语句验证刚刚创建的视图的内容，如下所示。

```
[quickstart.cloudera:21000] > select * from customers_view;

```

这将产生以下结果。

```
Query: select * from customers_view 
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
Fetched 6 row(s) in 4.80s

```

## 使用 Hue 创建视图

打开 Impala 查询编辑器，选择上下文**my_db**，然后在其中键入**Create View**语句，然后单击执行按钮，如以下屏幕截图所示。

![创建视图](img/638559b3c8d117dcf76662dd22353c16.png)

执行查询后，如果向下滚动，您可以看到在表列表中创建的名为**example的****视图，如下所示。**

**![创建视图和示例](img/7fdb2de341bb5ffb624379ff2d345d73.png)****