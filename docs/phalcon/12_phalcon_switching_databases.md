# Phalcon - 切换数据库

* * *

我们在我们的应用程序中使用了 MySQL 数据库。如果我们想中途更改数据库软件，也不会太难，只要我们的新数据库具有相同的数据结构即可。

## PostgreSQL

配置将连接到 PostgreSQL 数据库的 Web 应用程序。

这可以使用以下代码来实现。这些服务将包括**Phalcon\Db\Adapter\Pdo\Postgresql**

```
use Phalcon\Db\Adapter\Pdo\Postgresql;  

$config = [ 
   'host'     => 'localhost', 
   'dbname'   => 'blog_tutorial', 
   'port'     => 5432, 
   'username' => 'root', 
   'password' => '' 
];  

$connection = new Postgresql($config); 

```

## SQLite

**为了实现 SQLite 连接，应该使用Phalcon\Db\Adapter\Pdo\Sqlite**抽象类扩展配置。

```
<?php  

use Phalcon\Db\Adapter\Pdo\Sqlite;  

$connection = new Sqlite(['dbname' => '/tmp/blog_tutorial.sqlite']); 

```

## 甲骨文

**为了在 Phalcon 中实现 Oracle 数据库连接，需要使用Phalcon\Db\Adapter\Pdo\Oracle**抽象类扩展配置。

```
<?php  

use Phalcon\Db\Adapter\Pdo\Oracle;  

$config = array ( 
   "dbname" => "//localhost/blog_tutorial", 
   "username" => "root", 
   "password" => "" 
); 

$connection = new Phalcon\Db\Adapter\Pdo\Oracle($config); 

```