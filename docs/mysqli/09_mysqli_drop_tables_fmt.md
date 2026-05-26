# MySQLi - 删除表

删除现有的 MySQL 表非常容易，但删除任何现有表时需要非常小心，因为删除表后丢失的数据将无法恢复。

### 句法

下面是删除 MySQL 表的通用 SQL 语法 -

```sql
DROP TABLE table_name ;
```

## 从命令提示符删除表

要从命令提示符删除表，我们需要在 `mysql>` 提示符下执行 `DROP TABLE` SQL 命令。

### 例子

以下程序是删除 `tutorials_tbl` 的示例 -

```bash
root@host# mysql -u root -p
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> DROP TABLE tutorials_tbl
Query OK, 0 rows affected (0.8 sec)
mysql>
```

## 使用 PHP 脚本删除表

PHP 使用 `mysqli query()` 或 `mysql_query()` 函数删除 MySQL 表。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```php
$mysqli→query($sql,$resultmode)
```

| 参数 | 说明 |
| :--- | :--- |
| `$sql` | 必需 - 用于删除表的 SQL 查询。 |
| `$resultmode` | 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例来删除表 -

将以下示例复制并粘贴为 `mysql_example.php` -

```php
<html>
   <head>
      <title>Dropping MySQL Table</title>
   </head>
   <body>
      <?php
         $dbhost = 'localhost';
         $dbuser = 'root';
         $dbpass = 'root@123';
         $dbname = 'TUTORIALS';
         $mysqli = new mysqli($dbhost, $dbuser, $dbpass, $dbname);

         if($mysqli→connect_errno ) {
            printf("Connect failed: %s<br />", $mysqli→connect_error);
            exit();
         }
         printf('Connected successfully.<br />');

         if ($mysqli→query("Drop Table tutorials_tbl")) {
            printf("Table tutorials_tbl dropped successfully.<br />");
         }
         if ($mysqli→errno) {
            printf("Could not drop table: %s<br />", $mysqli→error);
         }
         $mysqli→close();
      ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的 `mysql_example.php` 并验证输出。

```
Connected successfully.
Table tutorials_tbl dropped successfully.
```