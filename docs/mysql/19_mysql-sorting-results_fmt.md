# MySQL - 对结果进行排序

我们已经看到了从 MySQL 表中获取数据的 `SELECT` 命令。当您选择行时，MySQL 服务器可以自由地以任何顺序返回它们，除非您通过说明如何对结果进行排序来指示它。但是，您可以通过添加一个 `ORDER BY` 子句来对结果集进行排序，该子句命名要排序的一个或多个列。

## 句法

以下代码块是 `SELECT` 命令的通用 SQL 语法以及 `ORDER BY` 子句，用于对 MySQL 表中的数据进行排序。

```sql
SELECT field1, field2,...fieldN table_name1, table_name2...
ORDER BY field1, [field2...] [ASC [DESC]]
```

- 您可以对任何字段的返回结果进行排序（如果该字段已列出）。
- 您可以对多个字段的结果进行排序。
- 您可以使用关键字 `ASC` 或 `DESC` 来按升序或降序排列结果。默认情况下，它是升序。
- 您可以按照通常的方式使用 `WHERE...LIKE` 子句来设置条件。

## 在命令提示符下使用 ORDER BY 子句

这将使用带有 `ORDER BY` 子句的 SQL `SELECT` 命令从 MySQL 表 `tutorials_tbl` 中获取数据。

### 例子

尝试以下示例，该示例按升序返回结果。

```sql
root@host# mysql -u root -p password;
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> SELECT * from tutorials_tbl ORDER BY tutorial_author ASC
+-------------+----------------+-----------------+-----------------+
| tutorial_id | tutorial_title | tutorial_author | submission_date |
+-------------+----------------+-----------------+-----------------+
|      2      |  Learn MySQL   |     Abdul S     |    2007-05-24   |   
|      1      |   Learn PHP    |    John Poul    |    2007-05-24   |   
|      3      | JAVA Tutorial  |     Sanjay      |    2007-05-06   |   
+-------------+----------------+-----------------+-----------------+
3 rows in set (0.42 sec)

mysql>
```

验证按升序列出的所有作者姓名。

## 在 PHP 脚本中使用 ORDER BY 子句

PHP 使用 `mysqli query()` 或 `mysql_query()` 函数从 MySQL 表中获取排序记录。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```php
$mysqli->query($sql,$resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 用于从表中获取排序记录的 SQL 查询。 |
| 2 | `$resultmode` 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例从表中获取排序记录 -

将以下示例复制并粘贴为 `mysql_example.php` -

```php
<html>
   <head>
      <title>Sorting MySQL Table records</title>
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

         $sql = "SELECT tutorial_id, tutorial_title, tutorial_author, submission_date FROM tutorials_tbl order by tutorial_title asc";

         $result = $mysqli->query($sql);

         if ($result->num_rows > 0) {
            while($row = $result->fetch_assoc()) {
               printf(
                  "Id: %s, Title: %s, Author: %s, Date: %d <br />", 
                  $row["tutorial_id"], 
                  $row["tutorial_title"], 
                  $row["tutorial_author"],
                  $row["submission_date"]
               );               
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

### 输出

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。

```
Connected successfully.
Id: 5, Title: Apache Tutorial, Author: Suresh, Date: 2021
Id: 2, Title: HTML Tutorial, Author: Mahesh, Date: 2021
Id: 1, Title: MySQL Tutorial, Author: Mahesh, Date: 2021
Id: 3, Title: PHP Tutorial, Author: Mahesh, Date: 2021
```