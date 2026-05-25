# MariaDB - PHP 语法

* * *

MariaDB 与多种编程语言和框架都能很好地合作，例如 PHP、C#、JavaScript、Ruby on Rails、Django 等。由于其简单性和历史足迹，PHP 仍然是所有可用语言中最受欢迎的。本指南将重点介绍与 MariaDB 合作的 PHP。

PHP 提供了一系列用于处理 MySQL 数据库的函数。这些函数执行访问或执行操作等任务，并且它们与 MariaDB 完全兼容。只需像调用任何其他 PHP 函数一样调用这些函数即可。

您将用于 MariaDB 的 PHP 函数符合以下格式 -

```
mysql_function(value,value,...);

```

函数的第二部分指定其操作。本指南中使用的两个函数如下 -

```
mysqli_connect($connect);
mysqli_query($connect,"SQL statement");

```

以下示例演示了 PHP 调用 MariaDB 函数的一般语法 -

```
<html>
   <head>
      <title>PHP and MariaDB</title>
   </head>

   <body>
      <?php
         $retval = mysql_function(value, [value,...]);

         if( !$retval ) {
            die ( "Error: Error message here" );
         }
         // MariaDB or PHP Statements
      ?>
   </body>
</html>

```

在下一节中，我们将使用 PHP 函数检查基本的 MariaDB 任务。