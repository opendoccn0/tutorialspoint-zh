# MySQL - WHERE 子句

我们已经看到了从 MySQL 表中获取数据的 SQL `SELECT` 命令。我们可以使用称为 `WHERE` 子句的条件子句来过滤结果。使用此 `WHERE` 子句，我们可以指定选择标准以从表中选择所需的记录。

## 句法

以下代码块具有 `SELECT` 命令的通用 SQL 语法，带有 `WHERE` 子句，用于从 MySQL 表中获取数据 -

```sql
SELECT field1, field2,...fieldN table_name1, table_name2...
[WHERE condition1 [AND [OR]] condition2.....
```

*   您可以使用一个或多个由逗号分隔的表来包含使用 `WHERE` 子句的各种条件，但 `WHERE` 子句是 `SELECT` 命令的可选部分。
*   您可以使用 `WHERE` 子句指定任何条件。
*   您可以使用 `AND` 或 `OR` 运算符指定多个条件。
*   `WHERE` 子句还可以与 `DELETE` 或 `UPDATE` SQL 命令一起使用来指定条件。

`WHERE` 子句的工作方式类似于任何编程语言中的 `if` 条件。该子句用于将给定值与 MySQL 表中可用的字段值进行比较。如果外部给定的值等于 MySQL 表中的可用字段值，则返回该行。

以下是可与 `WHERE` 子句一起使用的运算符列表。

假设字段 `A` 包含 10，字段 `B` 包含 20，则 -

| 操作员 | 描述 | 例子 |
| :--- | :--- | :--- |
| = | 检查两个操作数的值是否相等，如果相等，则条件成立。 | (`A` = `B`) 不正确。 |
| != | 检查两个操作数的值是否相等，如果不相等则条件成立。 | (`A` != `B`) 为真。 |
| > | 检查左操作数的值是否大于右操作数的值，如果是，则条件成立。 | (`A` > `B`) 不正确。 |
| < | 检查左操作数的值是否小于右操作数的值，如果是，则条件成立。 | (`A` < `B`) 为真。 |
| >= | 检查左操作数的值是否大于或等于右操作数的值，如果是，则条件成立。 | (`A` >= `B`) 不正确。 |
| <= | 检查左操作数的值是否小于或等于右操作数的值，如果是，则条件成立。 | (`A` <= `B`) 为真。 |

当您想要从表中获取选定的行时，特别是当您使用 MySQL `Join` 时，`WHERE` 子句非常有用。连接将在另一章中讨论。

使用主键搜索记录是一种常见的做法，可以使搜索速度更快。

如果给定条件与表中的任何记录都不匹配，则查询将不会返回任何行。

## 从命令提示符获取数据

这将使用带有 `WHERE` 子句的 SQL `SELECT` 命令从 MySQL 表 `tutorials_tbl` 中获取所选数据。

### 例子

以下示例将返回 `tutorials_tbl` 表中作者姓名为 `Sanjay` 的所有记录。

```sql
root@host# mysql -u root -p password;
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> SELECT * from tutorials_tbl WHERE tutorial_author = 'Sanjay';
+-------------+----------------+-----------------+-----------------+
| tutorial_id | tutorial_title | tutorial_author | submission_date |
+-------------+----------------+-----------------+-----------------+
|      3      | JAVA Tutorial  |      Sanjay     |    2007-05-21   |      
+-------------+----------------+-----------------+-----------------+
1 rows in set (0.01 sec)

mysql>
```

除非对字符串执行 `LIKE` 比较，否则比较不区分大小写。您可以使用 `BINARY` 关键字使搜索区分大小写，如下所示 -

```sql
root@host# mysql -u root -p password;
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> SELECT * from tutorials_tbl \
   WHERE BINARY tutorial_author = 'sanjay';
Empty set (0.02 sec)

mysql>
```

## 使用 PHP 脚本获取数据

PHP 使用 `mysqli query()` 或 `mysql_query()` 函数通过 `where` 子句选择 MySQL 表中的记录。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```php
$mysqli->query($sql,$resultmode)
```

| 先生。 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 使用 `Where` 子句在 MySQL 表中选择记录的 SQL 查询。 |
| 2 | `$结果模式` 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的 Behave。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例，使用表中的 `where` 子句选择记录 -

将以下示例复制并粘贴为 `mysql_example.php` -

```html
<html>
   <head>
      <title>Using Where Clause</title>
   </head>
   <body>
      <?php
         $dbhost = 'localhost';
         $dbuser = 'root';
         $dbpass = 'root@123';
         $dbname = 'TUTORIALS';
         $mysqli = new mysqli($dbhost, $dbuser, $dbpass, $dbname);

         if($mysqli->connect_errno ) {
            printf("Connect failed: %s<br />", $mysqli->connect_error);
            exit();
         }
         printf('Connected successfully.<br />');

         $sql = 'SELECT tutorial_id, tutorial_title, tutorial_author, submission_date 
            FROM tutorials_tbl where tutorial_author = "Mahesh"';

         $result = $mysqli->query($sql);

         if ($result->num_rows > 0) {
            while($row = $result->fetch_assoc()) {
               printf("Id: %s, Title: %s, Author: %s, Date: %d <br />", 
                  $row["tutorial_id"], 
                  $row["tutorial_title"], 
                  $row["tutorial_author"],
                  $row["submission_date"]);               
            }
         } else {
            printf('No record found.<br />');
         }
         mysqli_free_result($result);
         $mysqli->close();
      ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。在这里，我们在运行选择脚本之前在表中输入了多条记录。

```
Connected successfully.
Id: 1, Title: MySQL Tutorial, Author: Mahesh, Date: 2021
Id: 2, Title: HTML Tutorial, Author: Mahesh, Date: 2021
Id: 3, Title: PHP Tutorial, Author: Mahesh, Date: 2021
```