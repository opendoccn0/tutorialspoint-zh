# MySQLi - 删除数据库

## 使用 mysqladmin 删除数据库

您需要特殊权限才能创建或删除 MySQL 数据库。因此，假设您有权访问 root 用户，您可以使用`mysql` `mysqladmin`二进制文件创建任何数据库。

删除任何数据库时请务必小心，因为您将丢失数据库中的所有可用数据。

这是删除上一章中创建的数据库（TUTORIALS）的示例 -

```bash
[root@host]# mysqladmin -u root -p drop TUTORIALS
Enter password:******
```

这将向您发出警告，并确认您是否确实要删除该数据库。

```bash
Dropping the database is potentially a very bad thing to do.
Any data stored in the database will be destroyed.

Do you really want to drop the 'TUTORIALS' database [y/N] y
Database "TUTORIALS" dropped
```

## 使用 PHP 脚本删除数据库

PHP 使用`mysqli query()`或`mysql_query()`函数来删除 MySQL 数据库。该函数采用两个参数，成功时返回 TRUE，失败时返回 FALSE。

### 句法

```php
$mysqli→query($sql,$resultmode)
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | `$sql`必需 - 用于删除 MySQL 数据库的 SQL 查询。 |
| 2 | `$结果模式`可选 - 常量`MYSQLI_USE_RESULT`或`MYSQLI_STORE_RESULT`，具体取决于所需的Behave。默认情况下，使用`MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例来删除数据库 -

将以下示例复制并粘贴为`mysql_example.php` -

```php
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

访问部署在 apache Web 服务器上的`mysql_example.php`并验证输出。

```text
Connected successfully.
Database TUTORIALS dropped successfully.
```