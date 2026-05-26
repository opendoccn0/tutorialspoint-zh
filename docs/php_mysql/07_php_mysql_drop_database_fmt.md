# PHP 和 MySQL - 删除数据库示例

---

PHP 使用``mysqli query()``或``mysql_query()``函数来删除 MySQL 数据库。该函数采用两个参数，成功时返回 TRUE，失败时返回 FALSE。

## 句法

```
$mysqli->query($sql,$resultmode)
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | ``$sql``必需 - 用于删除 MySQL 数据库的 SQL 查询。 |
| 2 | ``$结果模式``可选 - 常量 MYSQLI_USE_RESULT 或 MYSQLI_STORE_RESULT，具体取决于所需的Behave。默认情况下，使用 MYSQLI_STORE_RESULT。 |

## 例子

尝试以下示例来删除数据库 -

将以下示例复制并粘贴为``mysql_example.php`` -

```
<html>
   <head><title>Dropping MySQL Database</title></head>
   <body>
      <?php
         $dbhost = 'localhost';
         $dbuser = 'root';
         $dbpass = 'root@123';
         $mysqli = new mysqli($dbhost, $dbuser, $dbpass);

         if($mysqli->connect_errno ) {
            printf("Connect failed: %s<br />", $mysqli->connect_error);
            exit();
         }
         printf('Connected successfully.<br />');

         if ($mysqli->query("Drop DATABASE TUTORIALS")) {
            printf("Database TUTORIALS dropped successfully.<br />");
         }
         if ($mysqli->errno) {
            printf("Could not drop database: %s<br />", $mysqli->error);
         }
         $mysqli->close();
      ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的``mysql_example.php``并验证输出。

```
Connected successfully.
Database TUTORIALS dropped successfully.
```