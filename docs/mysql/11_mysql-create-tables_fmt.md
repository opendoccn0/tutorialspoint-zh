# 创建 MySQL 表

首先，表创建命令需要以下详细信息 -
*   表名
*   字段名称
*   每个字段的定义

### 句法

以下是创建 MySQL 表的通用 SQL 语法 -
```sql
CREATE TABLE table_name (column_name column_type);
```

现在，我们将在`TUTORIALS`数据库中创建下表。
```sql
create table tutorials_tbl(
   tutorial_id INT NOT NULL AUTO_INCREMENT,
   tutorial_title VARCHAR(100) NOT NULL,
   tutorial_author VARCHAR(40) NOT NULL,
   submission_date DATE,
   PRIMARY KEY ( tutorial_id )
);
```

在这里，有几项需要解释 -
*   使用字段属性`NOT NULL`是因为我们不希望该字段为`NULL`。因此，如果用户尝试创建具有`NULL`值的记录，那么 MySQL 将引发错误。
*   字段属性`AUTO_INCREMENT`告诉 MySQL 继续将下一个可用数字添加到`id`字段。
*   关键字`PRIMARY KEY`用于将列定义为主键。您可以使用以逗号分隔的多个列来定义主键。

## 从命令提示符创建表

通过`mysql>`提示符可以轻松创建 MySQL 表。您将使用 SQL 命令`CREATE TABLE`来创建表。

### 例子

这是一个示例，它将创建`tutorials_tbl` -
```sql
root@host# mysql -u root -p
Enter password:*******
mysql> use TUTORIALS;
Database changed
mysql> CREATE TABLE tutorials_tbl(
   -> tutorial_id INT NOT NULL AUTO_INCREMENT,
   -> tutorial_title VARCHAR(100) NOT NULL,
   -> tutorial_author VARCHAR(40) NOT NULL,
   -> submission_date DATE,
   -> PRIMARY KEY ( tutorial_id )
   -> );
Query OK, 0 rows affected (0.16 sec)
mysql>
```

**注意** - MySQL 不会终止命令，除非您在 SQL 命令末尾给出分号 (`;`)。

## 使用 PHP 脚本创建表

PHP 使用`mysqli_query()`或`mysql_query()`函数创建 MySQL 表。该函数采用两个参数，成功时返回`TRUE`，失败时返回`FALSE`。

### 句法
```php
$mysqli->query($sql, $resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 用于创建 MySQL 表的 SQL 查询。 |
| 2 | `$resultmode` 可选 - 常量`MYSQLI_USE_RESULT`或`MYSQLI_STORE_RESULT`，具体取决于所需的行为。默认情况下，使用`MYSQLI_STORE_RESULT`。 |

### 例子

尝试以下示例来创建一个表 -
将以下示例复制并粘贴为`mysql_example.php` -
```php
<html>
   <head>
      <title>Creating MySQL Table</title>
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

         $sql = "CREATE TABLE tutorials_tbl( ".
            "tutorial_id INT NOT NULL AUTO_INCREMENT, ".
            "tutorial_title VARCHAR(100) NOT NULL, ".
            "tutorial_author VARCHAR(40) NOT NULL, ".
            "submission_date DATE, ".
            "PRIMARY KEY ( tutorial_id )); ";
         if ($mysqli->query($sql)) {
            printf("Table tutorials_tbl created successfully.<br />");
         }
         if ($mysqli->errno) {
            printf("Could not create table: %s<br />", $mysqli->error);
         }

         $mysqli->close();
      ?>
   </body>
</html>
```

### 输出

访问部署在 apache Web 服务器上的`mysql_example.php`并验证输出。
```
Connected successfully.
Table tutorials_tbl created successfully.
```