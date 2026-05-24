# PHP - 简介

* * *

PHP 最初是一个小型开源项目，随着越来越多的人发现它的有用性而不断发展。Rasmus Lerdorf 早在 1994 年就发布了 PHP 的第一个版本。

*   PHP 是“PHP：超文本预处理器”的递归缩写。

*   PHP 是一种嵌入在 HTML 中的服务器端脚本语言。它用于管理动态内容、数据库、会话跟踪，甚至构建整个电子商务网站。

*   它与许多流行的数据库集成，包括 MySQL、PostgreSQL、Oracle、Sybase、Informix 和 Microsoft SQL Server。

*   PHP 的执行速度非常快，尤其是在 Unix 端编译为 Apache 模块时。MySQL 服务器一旦启动，就会在创纪录的时间内执行非常复杂的查询，并产生巨大的结果集。

*   PHP 支持大量主要协议，例如 POP3、IMAP 和 LDAP。PHP4 添加了对 Java 和分布式对象体系结构（COM 和 CORBA）的支持，首次使 n 层开发成为可能。

*   PHP 是宽容的：PHP 语言试图尽可能地宽容。

*   PHP 语法与 C 类似。

## PHP的常见用途

*   PHP 执行系统功能，即它可以从系统上的文件创建、打开、读取、写入和关闭它们。

*   PHP可以处理表单，即从文件中收集数据，将数据保存到文件中，通过电子邮件您可以发送数据，将数据返回给用户。

*   您可以通过 PHP 添加、删除、修改数据库中的元素。

*   访问 cookie 变量并设置 cookie。

*   使用 PHP，您可以限制用户访问您网站的某些页面。

*   它可以加密数据。

## PHP的特点

五个重要特征使 PHP 的实用性成为可能 -

*   简单
*   效率
*   安全
*   灵活性
*   熟悉度

## PHP 中的“Hello World”脚本

要感受 PHP，首先从简单的 PHP 脚本开始。自从《你好，世界！》是一个重要的例子，首先我们将创建一个友好的小“Hello，World！” 脚本。

正如前面提到的，PHP 嵌入在 HTML 中。这意味着在您的普通 HTML（或 XHTML，如果您是最前沿的）中，您将有这样的 PHP 语句 -

[*现场演示*](http://tpcg.io/cJf0To) *```
<html>

   <head>
      <title>Hello World</title>
   </head>

   <body>
      <?php echo "Hello, World!";?>
   </body>

</html>

```

它将产生以下结果 -

```
Hello, World!

```

如果检查上述示例的 HTML 输出，您会注意到从服务器发送到 Web 浏览器的文件中不存在 PHP 代码。网页中存在的所有 PHP 都会被处理并从页面中剥离；从 Web 服务器返回到客户端的唯一内容是纯 HTML 输出。

所有 PHP 代码必须包含在 PHP 解析器可识别的三个特殊标记 ATE 之一内。

```
<?php PHP code goes here ?>

<?    PHP code goes here ?>

<script language = "php"> PHP code goes here </script>

```

最常见的标签是 <?php...?>，我们也将在教程中使用相同的标签。

从下一章开始，我们将从您机器上的 PHP 环境设置开始，然后我们将挖掘几乎所有与 PHP 相关的概念，让您熟悉 PHP 语言。*