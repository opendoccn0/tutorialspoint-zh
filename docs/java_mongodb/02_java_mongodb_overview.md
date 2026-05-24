# Java 和 MongoDB - 概述

* * *

MongoDB 开发团队提供了适用于 Java 的 MongoDB 驱动程序，并拥有各种可用资源。

使用 Java 连接到 MongoDB 的第一步是在 java 类路径中添加 mongodb 驱动程序，然后使用 mongodb API 连接到数据库。

## 连接到 MongoDB 数据库

假设 MongoDB 安装在本地并使用默认端口，然后以下语法连接到 MongoDB 数据库。

```
MongoClient mongoClient = MongoClients.create("mongodb://localhost:27017");

```

由于 MongoClient 假定了各种默认值，因此也可以使用以下方式使用它。

```
MongoClient mongoClient = MongoClients.create();

```

## 创建/连接到数据库

一旦 mongoClient 被实例化，它的 getDatabase() 方法就可以用来获取与数据库的连接。

```
MongoDatabase database = mongoClient.getDatabase("myDb"); 

```

如果数据库不存在，则上面的命令将创建相同的数据库。

在后续章节中，我们将看到使用 Java 对 MongoDB 进行各种操作。