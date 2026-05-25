# MySQLi - 简介

* * *

MySQLi 是 PHP 中 MySQL API 的扩展，从 PHP 5.0 开始引入。它也被称为 MySQL 改进扩展。MySQLi 背后的动机是利用 MySQL 4.1.3 及以上版本中提供的新功能。与 MySQL 扩展相比，它提供了许多优势。

*   MySQL 提供了面向对象的接口。它提供了面向对象和过程的方法来处理数据库操作。

## 面向对象的接口

```
<?php
   $mysqli = mysqli_connect("localhost", "user", "password", "database-name");

   $result = mysqli_query($mysqli, "SELECT 'Welcome to MySQLi' AS _msg FROM DUAL");
   $row = mysqli_fetch_assoc($result);
   echo $row['_msg'];
?>

```

## 程序方法

```
<?php
   $mysqli = new mysqli("localhost", "user", "password", "database-name");

   $result = $mysqli→query("SELECT 'Welcome to MySQLi' AS _msg FROM DUAL");
   $row = $result→fetch_assoc();
   echo $row['_msg'];
?>

```

*   MySQLi 支持准备好的语句。

*   MySQLi 支持多条语句。

*   MySQLi 支持事务。

*   MySQLi 提供增强的调试功能。