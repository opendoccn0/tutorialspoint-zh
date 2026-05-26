# MySQL - 更新查询

可能存在需要修改 MySQL 表中现有数据的需求。您可以使用 SQL `UPDATE`命令来执行此操作。这将修改任何 MySQL 表的任何字段值。

### 句法

以下代码块具有 `UPDATE`命令的通用 SQL 语法，用于修改 MySQL 表中的数据 -

```
UPDATE table_name SET field1 = new-value1, field2 = new-value2
[WHERE Clause]
```

*   您可以更新一个或多个字段。
*   您可以使用 `WHERE`子句指定任何条件。
*   您一次可以更新一个表中的值。

当您想要更新表中选定的行时，`WHERE`子句非常有用。

## 从命令提示符更新数据

这将使用带有 `WHERE`子句的 SQL `UPDATE`命令来更新 MySQL 表`tutorials_tbl`中的选定数据。

### 例子

以下示例将更新`tutorial_id`为 3 的记录的`tutorial_title`字段。

```
root@host# mysql -u root -p password;
Enter password:*******

mysql> use TUTORIALS;
Database changed

mysql> UPDATE tutorials_tbl 
   -> SET tutorial_title = 'Learning JAVA' 
   -> WHERE tutorial_id = 3;
Query OK, 1 row affected (0.04 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql>
```

## 使用 PHP 脚本更新数据

PHP 使用`mysqli_query()`或`mysql_query()`函数来更新 MySQL 表中的记录。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```
$mysqli->query($sql,$resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql`必需 - 用于更新 MySQL 表中记录的 SQL 查询。 |
| 2 | `$resultmode`可选 - 常量 `MYSQLI_USE_RESULT`或 `MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例来更新表中的记录 -

将以下示例复制并粘贴为 `mysql_example.php` -

```
<html>
   <head>
      <title>Updating MySQL Table</title>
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

         if ($mysqli->query('UPDATE tutorials_tbl set tutorial_title = "Learning Java" where tutorial_id = 4')) {
            printf("Table tutorials_tbl updated successfully.<br />");
         }
         if ($mysqli->errno) {
            printf("Could not update table: %s<br />", $mysqli->error);
         }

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

访问部署在 apache Web 服务器上的 `mysql_example.php`并验证输出。在这里，我们在运行选择脚本之前在表中输入了多条记录。

```
Connected successfully.
Table tutorials_tbl updated successfully.
Id: 1, Title: MySQL Tutorial, Author: Mahesh, Date: 2021
Id: 2, Title: HTML Tutorial, Author: Mahesh, Date: 2021
Id: 3, Title: PHP Tutorial, Author: Mahesh, Date: 2021
Id: 4, Title: Learning Java, Author: Mahesh, Date: 2021
Id: 5, Title: Apache Tutorial, Author: Suresh, Date: 2021
```