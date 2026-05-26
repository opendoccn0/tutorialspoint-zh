# PHP 和 MySQL - 概述

---

`MySQL` 可以很好地与 `PERL`、`C`、`C++`、`JAVA` 和 `PHP` 等各种编程语言结合使用。在这些语言中，`PHP` 因其 `Web` 应用程序开发功能而成为最受欢迎的语言。

`PHP` 提供了各种函数来访问 `MySQL` 数据库并操作 `MySQL` 数据库内的数据记录。您需要以与调用任何其他 `PHP` 函数相同的方式调用 `PHP` 函数。

与 `MySQL` 一起使用的 `PHP` 函数具有以下一般格式 -
```
mysql_function(value,value,...);
```
函数名称的第二部分是特定于函数的，通常是描述函数功能的单词。以下是我们将在教程中使用的两个函数 -
```
mysqli_connect($connect);
mysqli_query($connect,"SQL statement");
```
以下示例显示了 `PHP` 调用任何 `MySQL` 函数的通用语法。
```
<html>
   <head>
      <title>PHP with MySQL</title>
   </head>
<body>
      <?php
         $retval = mysql_function(value, [value,...]);
         if( !$retval ) {
            die ( "Error: a related error message" );
         }
         // Otherwise MySQL or PHP Statements
      ?>
   </body>
</html>
```
从下一章开始，我们将看到所有重要的 `MySQL` 功能以及 `PHP`。