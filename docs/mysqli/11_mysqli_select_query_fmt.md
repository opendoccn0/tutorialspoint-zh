# MySQLi - 选择查询

***

SQL `SELECT`命令用于从 MySQL 数据库获取数据。您可以在 `mysql>` 提示符以及任何脚本（如 PHP）中使用此命令。

### 句法

以下是从 MySQL 表中获取数据的 `SELECT` 命令的通用 SQL 语法 -

```
SELECT field1, field2,...fieldN 
FROM table_name1, table_name2...
[WHERE Clause]
[OFFSET M ][LIMIT N]
```

- 您可以使用一个或多个以逗号分隔的表来包含使用 `WHERE` 子句的各种条件，但 `WHERE` 子句是 `SELECT` 命令的可选部分。
- 您可以在单个 `SELECT` 命令中获取一个或多个字段。
- 您可以指定星号 (`*`) 来代替字段。在这种情况下，`SELECT` 将返回所有字段。
- 您可以使用 `WHERE` 子句指定任何条件。
- 您可以使用`OFFSET`指定一个偏移量，从该偏移量 `SELECT` 将开始返回记录。默认情况下，偏移量从零开始。
- 您可以使用`LIMIT`属性限制退货数量。

## 从命令提示符获取数据

这将使用 SQL `SELECT` 命令从 MySQL 表`tutorials_tbl`获取数据。

### 例子

以下示例将返回`tutorials_tbl`表中的所有记录-

```
root@host# mysql -u root -p password;
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> SELECT * from tutorials_tbl 
+-------------+----------------+-----------------+-----------------+
| tutorial_id | tutorial_title | tutorial_author | submission_date |
+-------------+----------------+-----------------+-----------------+
|           1 | Learn PHP      | John Poul       | 2007-05-21      |
|           2 | Learn MySQL    | Abdul S         | 2007-05-21      |
|           3 | JAVA Tutorial  | Sanjay          | 2007-05-21      |
+-------------+----------------+-----------------+-----------------+
3 rows in set (0.01 sec)

mysql>
```

## 使用 PHP 脚本获取数据

PHP 使用`mysqli query()`或`mysql_query()`函数从 MySQL 表中选择记录。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```
$mysqli->query($sql,$resultmode)
```

| 先生。 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql`必需 - 用于从 MySQL 表中选择记录的 SQL 查询。 |
| 2 | `$resultmode`可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的Behave。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例从表中选择一条记录 -

将以下示例复制并粘贴为 `mysql_example.php` -

```
<html>
   <head>
      <title>Creating MySQL Table</title>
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

         $sql = "SELECT tutorial_id, tutorial_title, tutorial_author, submission_date FROM tutorials_tbl";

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
Id: 4, Title: Java Tutorial, Author: Mahesh, Date: 2021
Id: 5, Title: Apache Tutorial, Author: Suresh, Date: 2021
```