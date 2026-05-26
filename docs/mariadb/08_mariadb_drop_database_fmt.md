# MariaDB - 删除数据库

---

在 MariaDB 中创建或删除数据库需要权限，通常仅授予 root 用户或管理员。在这些帐户下，您有两个删除数据库的选项：`mysqladmin` 二进制文件和 PHP 脚本。

请注意，删除的数据库是不可恢复的，因此执行此操作时请务必小心。此外，用于删除的 PHP 脚本不会在删除前提示您进行确认。

## `mysqladmin` 二进制文件

以下示例演示了如何使用 `mysqladmin` 二进制文件删除现有数据库：

```
[root@host]# mysqladmin -u root -p drop PRODUCTS
Enter password:******
mysql> DROP PRODUCTS
ERROR 1008 (HY000): Can't drop database 'PRODUCTS'; database doesn't exist
```

## PHP 删除数据库脚本

PHP 使用 `mysql_query()` 函数删除 MariaDB 数据库。该函数使用两个参数，其中一个参数是可选的，成功时返回 `true` 值，失败时返回 `false` 值。

### 句法

查看以下删除数据库脚本语法：

```
bool mysql_query( sql, connection );
```

参数的描述如下：

| 先生编号 | 参数及说明 |
| :--- | :--- |
| 1 | `sql`：此必需参数由执行操作所需的 SQL 查询组成。 |
| 2 | `connection`：如果未指定，此可选参数将使用最近使用的连接。 |

尝试以下示例代码来删除数据库：

```
<html>
   <head>
      <title>Delete a MariaDB Database</title>
   </head>
   <body>
      <?php
         $dbhost = 'localhost:3036';
         $dbuser = 'root';
         $dbpass = 'rootpassword';
         $conn = mysql_connect($dbhost, $dbuser, $dbpass);

         if(! $conn ) {
            die('Could not connect: ' . mysql_error());
         }
         echo 'Connected successfully<br />';

         $sql = 'DROP DATABASE PRODUCTS';
         $retval = mysql_query( $sql, $conn );

         if(! $retval ){
            die('Could not delete database: ' . mysql_error());
         }

         echo "Database PRODUCTS deleted successfully\n";
         mysql_close($conn);
      ?>
   </body>
</html>
```

成功删除后，您将看到以下输出：

```
Database PRODUCTS deleted successfully
```