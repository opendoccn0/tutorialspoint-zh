# PHP 和 MongoDB - 概述

* * *

PHP 开发团队为 PHP 提供了 MongoDB 驱动程序，并拥有各种可用资源。

使用 PHP 连接 MongoDB 的第一步是在 php ext 目录中添加 mongodb PHP 驱动程序 dll，并在 php.ini 中启用它，然后使用 mongodb API 连接到数据库。

## 连接到 MongoDB 数据库

假设 MongoDB 安装在本地并使用默认端口，然后以下语法连接到 MongoDB 数据库。

```
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

```

MongoDB Driver Manager 是对 mongodb 数据库进行所有操作的中心类。要连接 mongodb 数据库，我们首先准备一个命令，然后执行它来连接数据库。

```
$statistics = new MongoDB\Driver\Command(["dbstats" => 1]);
$cursor = $manager->executeCommand("mydb", $statistics);

```

执行命令后，如果 mydb 数据库不存在，则会创建该数据库，否则将连接该数据库。