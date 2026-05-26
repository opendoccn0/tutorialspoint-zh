# PHP 和 MySQL - 连接数据库示例

---

PHP 提供`mysqli`结构或`mysqli_connect()`函数来打开数据库连接。该函数采用六个参数，成功时返回 MySQL 链接标识符，失败时返回 FALSE。

## 句法

```
$mysqli = new mysqli($host, $username, $passwd, $dbName, $port, $socket);
```

### 参数说明

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$host`可选 - 运行数据库服务器的主机名。如果未指定，则默认值为`localhost:3306`。 |
| 2 | `$username`可选 - 访问数据库的用户名。如果未指定，则默认值将是拥有服务器进程的用户的名称。 |
| 3 | `$passwd`可选 - 访问数据库的用户的密码。如果未指定，则默认密码为空。 |
| 4 | `$dbName`可选 - 要执行查询的数据库名称。 |
| 5 | `$port`可选 - 尝试连接到 MySQL 服务器的端口号。 |
| 6 | `$socket`可选 - 应使用的套接字或命名管道。 |

您可以随时使用另一个 PHP 函数`close()`断开与 MySQL 数据库的连接。

## 句法

```
$mysqli->close();
```

## 例子

尝试以下示例来连接到 MySQL 服务器 -

将以下示例复制并粘贴为`mysql_example.php` -

```
<html>
   <head>
      <title>Connecting MySQL Server</title>
   </head>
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
         $mysqli->close();
      ?>
   </body>
</html>
```

## 输出

访问部署在 apache Web 服务器上的`mysql_example.php`并验证输出。

```
Connected successfully.
```