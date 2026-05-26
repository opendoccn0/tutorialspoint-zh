# PHP 和 MySQL - 选择数据库示例

---

PHP 使用`mysqli_select_db`函数来选择要执行查询的数据库。该函数采用两个参数，成功时返回 TRUE，失败时返回 FALSE。

## 句法

```
mysqli_select_db ( mysqli $link , string $dbname ) : bool
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | `$链接`必需 - 由`mysqli_connect()`或`mysqli_init()`返回的链接标识符。 |
| 2 | `$数据库名称`必需 - 要连接的数据库的名称。 |

## 例子

尝试以下示例来选择数据库 -

将以下示例复制并粘贴为`mysql_example.php` -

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

访问部署在 apache Web 服务器上的`mysql_example.php`并验证输出。

```
Database TUTORIALS selected successfully
```