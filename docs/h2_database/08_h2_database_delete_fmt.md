# H2 数据库 - 删除

***

SQL `DELETE` 查询用于从表中删除现有记录。我们可以将 `WHERE` 子句与 `DELETE` 查询一起使用来删除选定的记录，否则所有记录将被删除。

## 句法

以下是删除命令的通用查询语法。

```
DELETE [ TOP term ] FROM tableName [ WHERE expression ] [ LIMIT term ]
```

上述语法从表中删除行。如果指定 `TOP` 或 `LIMIT`，则最多删除指定数量的行（如果为 `null` 或小于零则没有限制）。

## 例子

考虑具有以下记录的 `CUSTOMER` 表。

```
+----+----------+-----+-----------+----------+ 
| ID | NAME     | AGE | ADDRESS   | SALARY   | 
+----+----------+-----+-----------+----------+ 
|  1 | Ramesh   |  32 | Ahmedabad |  2000.00 | 
|  2 | Khilan   |  25 | Delhi     |  1500.00 | 
|  3 | kaushik  |  23 | Kota      |  2000.00 | 
|  4 | Chaitali |  25 | Mumbai    |  6500.00 | 
|  5 | Hardik   |  27 | Bhopal    |  8500.00 | 
|  6 | Komal    |  22 | MP        |  4500.00 | 
|  7 | Muffy    |  24 | Indore    | 10000.00 | 
+----+----------+-----+-----------+----------+
```

以下命令将删除 `ID` 为 6 的客户的详细信息。

```
DELETE FROM CUSTOMERS WHERE ID = 6;
```

执行上述命令后，通过执行以下命令检查 `Customer` 表。

```
SELECT * FROM CUSTOMERS;
```

上面的命令产生以下输出 -

```
+----+----------+-----+-----------+----------+ 
| ID | NAME     | AGE | ADDRESS   | SALARY   | 
+----+----------+-----+-----------+----------+ 
|  1 | Ramesh   |  32 | Ahmedabad |  2000.00 | 
|  2 | Khilan   |  25 | Delhi     |  1500.00 | 
|  3 | kaushik  |  23 | Kota      |  2000.00 | 
|  4 | Chaitali |  25 | Mumbai    |  6500.00 | 
|  5 | Hardik   |  27 | Bhopal    |  8500.00 | 
|  7 | Muffy    |  24 | Indore    | 10000.00 | 
+----+----------+-----+-----------+----------+
```

如果我们想删除 `CUSTOMERS` 表中的所有记录，我们不使用 `WHERE` 子句。`DELETE` 查询如下。

```
DELETE FROM CUSTOMER;
```

执行上述命令后，`Customer`表中将没有可用记录。