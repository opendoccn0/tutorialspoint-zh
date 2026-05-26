# Python MySQL - 游标对象

`mysql-connector-python`（和类似库）的 `MySQLCursor` 用于执行与 MySQL 数据库通信的语句。

使用它的方法，您可以执行 SQL 语句、从结果集中获取数据、调用过程。

您可以使用 `Connection` 对象/类的 `cursor()` 方法创建 `Cursor` 对象。

## 例子

```python
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb'
)
#Creating a cursor object using the cursor() method
cursor = conn.cursor()
```

## 方法

以下是 `Cursor` 类/对象提供的各种方法。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `callproc()` 该方法用于调用现有的 MySQL 数据库程序。 |
| 2 | `close()` 该方法用于关闭当前光标对象。 |
| 3 | `info()` 此方法提供有关上次查询的信息。 |
| 4 | `executemany()` 该方法接受一系列参数列表。准备 MySQL 查询并使用所有参数执行它。 |
| 5 | `execute()` 此方法接受 MySQL 查询作为参数并执行给定的查询。 |
| 6 | `fetchall()` 此方法检索查询结果集中的所有行并将它们作为元组列表返回。（如果我们在检索几行后执行此操作，它将返回剩余的行） |
| 7 | `fetchone()` 此方法获取查询结果中的下一行并将其作为元组返回。 |
| 8 | `fetchmany()` 此方法与 `fetchone()` 类似，但它检索查询结果集中的下一组行，而不是单个行。 |
| 9 | `fetchwarnings()` 此方法返回上次执行的查询生成的警告。 |

## 特性

以下是 `Cursor` 类的属性：

| 编号 | 属性及描述 |
| :--- | :--- |
| 1 | `column_names` 这是一个只读属性，它返回包含结果集的列名的列表。 |
| 2 | `description` 这是一个只读属性，它返回包含结果集中列的描述的列表。 |
| 3 | `lastrowid` 这是一个只读属性，如果表中有任何自动递增列，则返回上次 INSERT 或 UPDATE 操作中为该列生成的值。 |
| 4 | `rowcount` 这将返回 SELECT 和 UPDATE 操作时返回/更新的行数。 |
| 5 | `statement` 该属性返回最后执行的语句。 |