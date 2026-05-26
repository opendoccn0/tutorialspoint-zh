# MariaDB - 连接

与 MariaDB 建立连接的一种方法是在命令提示符下使用 `mysql` 二进制文件。

## MYSQL 二进制

查看下面给出的示例。

```
[root@host]# mysql -u root -p

Enter password:******
```

上面给出的代码连接到 MariaDB 并提供用于执行 SQL 命令的命令提示符。输入代码后，应出现一条欢迎消息，指示连接成功，并显示版本号。

```
Welcome to the MariaDB monitor. Commands end with ; or \g. 
Your MariaDB connection id is 122323232 
Server version: 5.5.40-MariaDB-log

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.  
mysql>
```

该示例使用 `root` 访问权限，但任何具有权限的用户当然都可以访问 MariaDB 提示符并执行操作。

使用 `exit` 命令断开与 MariaDB 的连接，如下所示：

```
mysql> exit
```

## PHP 连接脚本

连接和断开 MariaDB 的另一种方法是使用 PHP 脚本。PHP 提供了 `mysql_connect()` 函数来打开数据库连接。它使用五个可选参数，并在连接成功后返回 MariaDB 链接标识符，在连接失败时返回 `false`。它还提供了用于关闭数据库连接的 `mysql_close()` 函数，该函数使用单个参数。

### 句法

查看以下 PHP 连接脚本语法：

```
connection mysql_connect(server,user,passwd,new_link,client_flag);
```

参数的描述如下：

| 编号 | 参数及说明 |
| :--- | :--- |
| 1 | **server** 该可选参数指定运行数据库服务器的主机名。它的默认值为 `"localhost:3306"`。 |
| 2 | **user** 该可选参数指定访问数据库的用户名。它的默认值是服务器的所有者。 |
| 3 | **passwd** 该可选参数指定用户的密码。其默认值为空。 |
| 4 | **new_link** 此可选参数指定在使用相同参数第二次调用 `mysql_connect()` 时，而不是新连接时，将返回当前连接的标识符。 |
| 5 | **client_flag** 此可选参数使用以下常量值的组合：<br>• `MYSQL_CLIENT_SSL` - 它使用 SSL 加密。<br>• `MYSQL_CLIENT_COMPRESS` - 它使用压缩协议。<br>• `MYSQL_CLIENT_IGNORE_SPACE` - 它允许函数名称后有空格。<br>• `MYSQL_CLIENT_INTERACTIVE` - 它允许在关闭连接之前交互超时秒数的不活动。 |

查看下面给出的 PHP 断开连接脚本语法：

```
bool mysql_close ( resource $link_identifier );
```

如果省略该资源，最近打开的资源将关闭。成功关闭时返回 `true` 值，否则返回 `false` 值。

尝试以下示例代码来连接 MariaDB 服务器：

```
<html>
   <head>
      <title>Connect to MariaDB Server</title>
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
         mysql_close($conn);
      ?>
   </body>
</html>
```

连接成功后，您将看到以下输出：

```
Connected successfully
```