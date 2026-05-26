# MySQLi - PHP 语法

MySQL 可以很好地与 PERL、C、C++、JAVA 和 PHP 等各种编程语言结合使用。在这些语言中，PHP 因其 Web 应用程序开发功能而成为最受欢迎的语言。

本教程主要关注在 PHP 环境中使用 MySQL。如果您对带有 PERL 的 MySQL 感兴趣，那么您可以考虑阅读 [PERL](/perl/perl_database.htm) 教程。

## PHP 中的 MySQL 函数

PHP 提供了各种函数来访问 MySQL 数据库并操作 MySQL 数据库内的数据记录。您需要以与调用任何其他 PHP 函数相同的方式调用 PHP 函数。

### 函数格式

与 MySQL 一起使用的 PHP 函数具有以下一般格式：

```
mysqli *function*(value,value,...);
```

函数名称的第二部分是特定于函数的，通常是描述函数功能的单词。以下是我们将在教程中使用的两个函数：

```
$mysqli = new mysqli($dbhost, $dbuser, $dbpass, $dbname);
mysqli->query(,"SQL statement");
```

### PHP 调用 MySQL 函数的通用语法

以下示例显示了 PHP 调用任何 MySQL 函数的通用语法。

```
<html>
   <head>
      <title>PHP with MySQL</title>
   </head>
   <body>
      <?php
         $retval = mysqli->function(value, [value,...]);
         if( !$retval ) {
            die ( "Error: a related error message" );
         }
         // Otherwise MySQL  or PHP Statements
      ?>
   </body>
</html>
```

从下一章开始，我们将看到所有重要的 MySQL 功能以及 PHP。