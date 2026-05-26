# MySQLi - 选择数据库

连接到 MySQL 服务器后，需要选择要使用的数据库。这是因为 MySQL 服务器可能有多个可用的数据库。

## 从命令提示符中选择 MySQL 数据库

从 `mysql>` 提示符中选择数据库非常简单。您可以使用 SQL 命令来选择数据库。

### 例子

这是选择名为 `TUTORIALS` 的数据库的示例-

```
[root@host]# mysql -u root -p
Enter password:******
mysql> use TUTORIALS;
Database changed
mysql> 
```

现在，您已经选择了 `TUTORIALS` 数据库，后续的所有操作都将在 `TUTORIALS` 数据库上进行。

**注意**- 所有数据库名称、表名称、表字段名称均区分大小写。因此，在给出任何 SQL 命令时，您必须使用正确的名称。

## 使用 PHP 脚本选择 MySQL 数据库

PHP 使用 `mysqli_select_db` 函数来选择要执行查询的数据库。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```
mysqli_select_db ( mysqli $link , string $dbname ) : bool
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | `$链接` 必需 - 由 `mysqli_connect()` 或 `mysqli_init()` 返回的链接标识符。 |
| 2 | `$数据库名称` 必需 - 要连接的数据库的名称。 |

### 例子

尝试以下示例来选择数据库 -

将以下示例复制并粘贴为 `mysql_example.php` -

```
<html>
   <head>
      <title>Selecting MySQL Database</title>
   </head>
   <body>
   <?php
      $dbhost = 'localhost';
      $dbuser = 'root';
      $dbpass = 'root@123';
      $conn = mysqli_connect($dbhost, $dbuser, $dbpass);

      if(! $conn ) {
         die('Could not connect: ' . mysqli_error($conn));
      }
      echo 'Connected successfully<br />';

      $retval = mysqli_select_db( $conn, 'TUTORIALS' );

      if(! $retval ) {
         die('Could not select database: ' . mysqli_error($conn));
      }
      echo "Database TUTORIALS selected successfully\n";
      mysqli_close($conn);
   ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。

```
Database TUTORIALS selected successfully
```