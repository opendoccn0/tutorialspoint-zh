# MariaDB - 选择数据库

* * *

连接到 MariaDB 后，您必须选择要使用的数据库，因为可能存在许多数据库。有两种方法可以执行此任务：从命令提示符或通过 PHP 脚本。

## 命令提示符

在命令提示符下选择数据库时，只需使用 SQL 命令**“use”**即可-

```
[root@host]# mysql -u root -p

Enter password:******

mysql> use PRODUCTS;

Database changed

mysql> SELECT database();  
+-------------------------+ 
| Database                | 
+-------------------------+ 
| PRODUCTS                | 
+-------------------------+ 

```

选择数据库后，所有后续命令都将在所选数据库上运行。

**注意**- 所有名称（例如数据库、表、字段）均区分大小写。确保命令符合正确的大小写。

## PHP 选择数据库脚本

PHP提供了**mysql_select_db**函数用于数据库选择。该函数使用两个参数，其中一个参数是可选的，并在成功选择时返回“true”值，在失败时返回 false 值。

### 句法

查看以下选择数据库脚本语法。

```
bool mysql_select_db( db_name, connection );

```

参数的描述如下 -

| 序列号 | 参数及说明 |
| 1 | **数据库名称**此必需参数指定要使用的数据库的名称。 |
| 2 | **联系**如果未指定，此可选参数将使用最近使用的连接。 |

尝试以下示例代码来选择数据库 -

```
<html>
   <head>
      <title>Select a MariaDB Database</title>
   </head>

   <body>
      <?php
         $dbhost = 'localhost:3036';
         $dbuser = 'guest1';
         $dbpass = 'guest1a';
         $conn = mysql_connect($dbhost, $dbuser, $dbpass);

         if(! $conn ) {
            die('Could not connect: ' . mysql_error());
         }
         echo 'Connected successfully';

         mysql_select_db( 'PRODUCTS' );
         mysql_close($conn);
      ?>
   </body>
</html>

```

成功选择后，您将看到以下输出 -

```
mysql> Connected successfully 

```