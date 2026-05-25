# PHP 和 MySQL - 数据库信息示例

* * *

MySQL 中有一些重要的命令，可以在 MySQL 提示符下执行，也可以使用 PHP 等任何脚本来获取有关数据库服务器的各种重要信息。

| 先生。 | 命令与说明 |
| 1 | **选择版本( )**服务器版本字符串 |
| 2 | **选择数据库( )**当前数据库名称（如果没有则为空） |
| 3 | **选择用户( )**当前用户名 |
| 4 | **显示状态**服务器状态指示灯 |
| 5 | **显示变量**服务器配置变量 |

## 例子

尝试以下示例来获取数据库信息 -

将以下示例复制并粘贴为 mysql_example.php -

```
<html>
   <head>
      <title>Getting MySQL Database Info</title>
   </head>
   <body>
      <?php
         $dbhost = 'localhost';
         $dbuser = 'root';
         $dbpass = 'root@123';
         $dbname = 'TUTORIALS';
         $mysqli = new mysqli($dbhost, $dbuser, $dbpass, $dbname);
         $tutorial_count = null;

         if($mysqli->connect_errno ) {
            printf("Connect failed: %s<br />", $mysqli->connect_error);
            exit();
         }
         printf('Connected successfully.<br />');

         if ($result = mysqli_query($mysqli, "SELECT DATABASE()")) {
            $row = mysqli_fetch_row($result);
            printf("Default database is %s<br />", $row[0]);
            mysqli_free_result($result);
         }
         $mysqli->close();
      ?>
   </body>
</html>

```

## 输出

访问部署在 apache Web 服务器上的 mysql_example.php 并验证输出。

```
Connected successfully.
Default database is tutorials

```