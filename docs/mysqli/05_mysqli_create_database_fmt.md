# MySQLi - 创建数据库

## 使用 mysqladmin 创建数据库

您需要特殊权限才能创建或删除 MySQL 数据库。因此，假设您有权访问 root 用户，您可以使用 `mysqladmin` 二进制文件创建任何数据库。

### 例子

这是一个创建名为 `TUTORIALS` 的数据库的简单示例：

```
[root@host]# mysqladmin -u root -p create TUTORIALS
Enter password:******
```

这将创建一个名为 `TUTORIALS` 的 MySQL 数据库。

## 使用 PHP 脚本创建数据库

PHP 使用 `mysqli query()` 或 `mysql_query()` 函数来创建或删除 MySQL 数据库。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```
$mysqli->query($sql, $resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 用于创建 MySQL 数据库的 SQL 查询。 |
| 2 | `$resultmode` 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例来创建数据库。

将以下示例复制并粘贴为 `mysql_example.php`：

```php
<html>
   <head><title>Creating MySQL Database</title></head>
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

         if ($mysqli->query("CREATE DATABASE TUTORIALS")) {
            printf("Database TUTORIALS created successfully.<br />");
         }
         if ($mysqli->errno) {
            printf("Could not create database: %s<br />", $mysqli->error);
         }

         $mysqli->close();
      ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。

```
Connected successfully.
Database TUTORIALS created successfully.
```