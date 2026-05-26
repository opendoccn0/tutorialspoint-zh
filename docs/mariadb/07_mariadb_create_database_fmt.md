# MariaDB - 创建数据库

在 MariaDB 中创建或删除数据库需要通常仅授予 root 用户或管理员的权限。在这些帐户下，您有两个选项用于创建数据库 - `mysqladmin` 二进制文件和 PHP 脚本。

## mysqladmin 二进制文件

以下示例演示了如何使用 `mysqladmin` 二进制文件创建名为 `Products` 的数据库-

```
[root@host]# mysqladmin -u root -p create PRODUCTS
Enter password:******
```

## PHP 创建数据库脚本

PHP 使用 `mysql_query` 函数创建 MariaDB 数据库。该函数使用两个参数，其中一个参数是可选的，成功时返回“true”值，失败时返回“false”值。

### 句法

查看以下 `创建数据库脚本` 语法 -

```
bool mysql_query( sql, connection );
```

参数的描述如下 -

| 序列号 | 参数及说明 |
| --- | --- |
| 1 | `sql` 此必需参数由执行操作所需的 SQL 查询组成。 |
| 2 | `联系` 如果未指定，此可选参数将使用最近使用的连接。 |

尝试以下示例代码来创建数据库 -

```
<html>
   <head>
      <title>Create a MariaDB Database</title>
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
         $sql = 'CREATE DATABASE PRODUCTS';
         $retval = mysql_query( $sql, $conn );

         if(! $retval ) {
            die('Could not create database: ' . mysql_error());
         }

         echo "Database PRODUCTS created successfully\n";
         mysql_close($conn);
      ?>
   </body>
</html>
```

成功删除后，您将看到以下输出 -

```
mysql> Database PRODUCTS created successfully 
mysql> SHOW DATABASES; 
+-----------------------+ 
| Database              | 
+-----------------------+ 
| PRODUCTS              | 
+-----------------------+
```