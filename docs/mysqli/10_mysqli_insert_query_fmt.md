# MySQLi - 插入查询

要将数据插入 MySQL 表，您需要使用 SQL `INSERT INTO`命令。您可以使用 `mysql>` 提示符或使用任何脚本（例如 PHP）将数据插入 MySQL 表中。

### 句法

以下是 `INSERT INTO` 命令的通用 SQL 语法，用于将数据插入 MySQL 表：

```sql
INSERT INTO table_name ( field1, field2,...fieldN )
   VALUES
   ( value1, value2,...valueN );
```

要插入字符串数据类型，需要将所有值保留在双引号或单引号中。例如“值”。

## 从命令提示符插入数据

要从命令提示符插入数据，我们将使用 SQL `INSERT INTO` 命令将数据插入 MySQL 表 `tutorials_tbl`。

### 例子

以下示例将在 `tutorials_tbl` 表中创建3条记录：

```sql
root@host# mysql -u root -p password;
Enter password:*******
mysql> use TUTORIALS;
Database changed

mysql> INSERT INTO tutorials_tbl 
   →(tutorial_title, tutorial_author, submission_date)
   →VALUES
   →("Learn PHP", "John Poul", NOW());
Query OK, 1 row affected (0.01 sec)

mysql> INSERT INTO tutorials_tbl
   →(tutorial_title, tutorial_author, submission_date)
   →VALUES
   →("Learn MySQL", "Abdul S", NOW());
Query OK, 1 row affected (0.01 sec)

mysql> INSERT INTO tutorials_tbl
   →(tutorial_title, tutorial_author, submission_date)
   →VALUES
   →("JAVA Tutorial", "Sanjay", '2007-05-06');
Query OK, 1 row affected (0.01 sec)
mysql>
```

**注意** - 请注意所有箭头符号 (→) 并不是 SQL 命令的一部分。它们指示新行，并且由 MySQL 提示符自动创建，同时按 Enter 键，而不在命令的每行末尾给出分号。

在上面的示例中，我们没有提供 `tutorial_id`，因为在创建表时，我们已经为此字段指定了 `AUTO_INCRMENT` 选项。因此 MySQL 会自动插入这些 ID。这里，`NOW()` 是一个 MySQL 函数，它返回当前日期和时间。

## 使用 PHP 脚本插入数据

PHP 使用 `mysqli query()` 或 `mysql_query()` 函数将记录插入 MySQL 表中。该函数采用两个参数，成功时返回 `TRUE`，失败时返回 `FALSE`。

### 句法

```php
$mysqli->query($sql,$resultmode)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - 用于将记录插入表中的 SQL 查询。 |
| 2 | `$resultmode` 可选 - 常量 `MYSQLI_USE_RESULT` 或 `MYSQLI_STORE_RESULT`，具体取决于所需的 Behave。默认情况下，使用 `MYSQLI_STORE_RESULT`。 |

### 例子

此示例将从用户处获取三个参数并将它们插入到 MySQL 表中。

将以下示例复制并粘贴为 `mysql_example.php`：

```php
<html>
   <head>
      <title>Add New Record in MySQL Database</title>
   </head>
   <body>
      <?php
         if(isset($_POST['add'])) {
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

            if(! get_magic_quotes_gpc() ) {
               $tutorial_title = addslashes ($_POST['tutorial_title']);
               $tutorial_author = addslashes ($_POST['tutorial_author']);
            } else {
               $tutorial_title = $_POST['tutorial_title'];
               $tutorial_author = $_POST['tutorial_author'];
            }
            $submission_date = $_POST['submission_date'];
            $sql = "INSERT INTO tutorials_tbl ".
               "(tutorial_title,tutorial_author, submission_date) "."VALUES ".
               "('$tutorial_title','$tutorial_author','$submission_date')";

            if ($mysqli->query($sql)) {
               printf("Record inserted successfully.<br />");
            }
            if ($mysqli->errno) {
               printf("Could not insert record into table: %s<br />", $mysqli->error);
            }
            $mysqli->close();
         } else {
      ?>  
      <form method = "post" action = "<?php $_PHP_SELF ?>">
         <table width = "600" border = "0" cellspacing = "1" cellpadding = "2">
            <tr>
               <td width = "250">Tutorial Title</td>
               <td><input name = "tutorial_title" type = "text" id = "tutorial_title"></td>
            </tr>         
            <tr>
               <td width = "250">Tutorial Author</td>
               <td><input name = "tutorial_author" type = "text" id = "tutorial_author"></td>
            </tr>         
            <tr>
               <td width = "250">Submission Date [   yyyy-mm-dd ]</td>
               <td><input name = "submission_date" type = "text" id = "submission_date"></td>
            </tr>      
            <tr>
               <td width = "250"> </td>
               <td></td>
            </tr>         
            <tr>
               <td width = "250"> </td>
               <td><input name = "add" type = "submit" id = "add"  value = "Add Tutorial"></td>
            </tr>
         </table>
      </form>
   <?php
      }
   ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的 `mysql_example.php`，输入详细信息并验证提交表单时的输出。

```
Record inserted successfully.
```

在进行数据插入时，最好使用函数 `get_magic_quotes_gpc()` 来检查当前的 magic quote 配置是否已设置。如果此函数返回 `false`，则使用函数 `addslashes()` 在引号前添加斜杠。

您可以进行许多验证来检查输入的数据是否正确，并可以采取适当的操作。