# PHP 和 MySQL - 使用联接示例

PHP 使用`mysqli query()`或`mysql_query()`函数通过连接从 MySQL 表中获取记录。该函数采用两个参数，成功时返回 TRUE，失败时返回 FALSE。

## 句法

```php
$mysqli->query($sql,$resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 使用 Join 从多个表中获取记录的 SQL 查询。 |
| 2 | `$resultmode` 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

首先使用以下脚本在 MySQL 中创建一个表并插入两条记录。

```sql
create table tcount_tbl(
   tutorial_author VARCHAR(40) NOT NULL,
   tutorial_count int
);

insert into tcount_tbl values('Mahesh', 3);
insert into tcount_tbl values('Suresh', 1);
```

## 例子

尝试以下示例以使用 Join 从两个表中获取记录。

将以下示例复制并粘贴为 `mysql_example.php`：

```php
<html>
   <head>
      <title>Using joins on MySQL Tables</title>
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

         $sql = 'SELECT a.tutorial_id, a.tutorial_author, b.tutorial_count
                 FROM tutorials_tbl a, tcount_tbl b
                 WHERE a.tutorial_author = b.tutorial_author';
         $result = $mysqli->query($sql);

         if ($result->num_rows > 0) {
            while($row = $result->fetch_assoc()) {
               printf("Id: %s, Author: %s, Count: %d <br />",
                  $row["tutorial_id"],
                  $row["tutorial_author"],
                  $row["tutorial_count"]);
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

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。

```
Connected successfully.
Id: 1, Author: Mahesh, Count: 3
Id: 2, Author: Mahesh, Count: 3
Id: 3, Author: Mahesh, Count: 3
Id: 5, Author: Suresh, Count: 1
```